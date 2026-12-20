"""Backend of the student support dashboard.

Start this file with:  python3 backend.py
The dashboard opens at http://127.0.0.1:8000 and is visible only on this computer.
"""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qsl
import json
import numpy as np
import pandas as pd
import presentation
import profiles

HERE = Path(__file__).resolve().parent
PERSPECTIVES = ['Background', 'Access', 'Habits']


# ---------- Closest profiles ----------
def closest_profiles(data, student):
    # Measure the distance to every group mean and keep the two nearest.
    rows = []
    for perspective in PERSPECTIVES:
        scaler, model = data['models'][perspective]
        names = data['names'][perspective]
        distances = model.transform(scaler.transform(student[data['inputs'][perspective]]))[0]
        first, second = np.argsort(distances)[:2]
        close = distances[first] / distances[second] > data['close_limit']
        rows.append({'perspective': perspective, 'profile': names[first],
                     'also_close_to': names[second] if close else None})
    return rows


# ---------- New student page ----------
def place_student(data, answers):
    # Combine and limit the answers in the same way as the clustering inputs.
    student = pd.DataFrame([answers])
    student['parent_edu'] = student[['mother', 'father']].max(axis=1)
    student['total_alc'] = student['Dalc'] + student['Walc']
    student['absences'] = np.log1p(student['absences'])
    for column, cap in data['caps'].items():
        student[column] = student[column].clip(upper=cap)
    return closest_profiles(data, student)


def read_answers(data, sent):
    # Accept only complete answers inside the limits of the form.
    answers = {}
    for field in data['fields']:
        if field['name'] not in sent:
            raise ValueError(f"{field['label']} is missing")
        value = float(sent[field['name']])
        if 'options' in field:
            valid = value in [option[0] for option in field['options']]
        else:
            valid = field['min'] <= value <= field['max']
        if not valid:
            raise ValueError(f"{field['label']} is not valid")
        answers[field['name']] = value
    return answers


# ---------- Profiles page ----------
def key_numbers(students):
    # Calculate the same indicators for any group of students.
    if len(students) == 0:
        return {'students': 0}
    return {'students': len(students),
            'mean_g3': round(float(students['G3'].mean()), 2),
            'below_10': round(float(100 * (students['G3'] < 10).mean()), 1),
            'mean_absences': round(float(students['absences'].mean()), 2),
            'median_study': float(students['studytime'].median())}


def grade_shares(students):
    # Give the share of students with each grade from 0 to 20.
    counts = students['G3'].value_counts().reindex(range(21), fill_value=0)
    return (100 * counts / max(len(students), 1)).round(1).tolist()


def filter_students(students, filters, skip=None):
    # Keep the students that match every selected filter, except the skipped one.
    for column in ['school'] + PERSPECTIVES:
        if filters.get(column) and column != skip:
            students = students[students[column] == filters[column]]
    return students


def profile_page(data, filters):
    students = data['students']
    selected = filter_students(students, filters)

    # Count each profile without its own filter, so the other bars stay visible.
    bars = {}
    for perspective in PERSPECTIVES:
        group = filter_students(students, filters, skip=perspective)
        counts = group[perspective].value_counts()
        bars[perspective] = [{'profile': name, 'students': int(counts.get(name, 0)),
                              'share': round(100 * int(counts.get(name, 0)) / max(len(group), 1), 1)}
                             for name in sorted(data['names'][perspective].values())]
    return {'ids': selected['id'].tolist(), 'selected': key_numbers(selected), 'all': key_numbers(students), 'bars': bars,
            'combined': combined_map(data, filters.get('school')),
            'grades': grade_shares(selected), 'all_grades': grade_shares(students),
            'support': [{'profile': filters[p], **data['support'][filters[p]]}
                        for p in PERSPECTIVES if filters.get(p) in data['support']]}


def combined_map(data, school):
    # Describe the students of one group: final grades below 10 and the two mean grade changes.
    def describe(students):
        result = {'students': len(students), 'below_10': int((students['G3'] < 10).sum())}
        for change in ['g2_change', 'g3_change']:
            result[change] = round(float(students[change].mean()), 2) if len(students) else None
        return result

    # Repeat it for every combination of the three perspectives.
    students = filter_students(data['students'], {'school': school})
    cells = [{**dict(zip(PERSPECTIVES, names)), **describe(group)} for names, group in students.groupby(PERSPECTIVES)]

    # Add the totals of every cluster and the largest cell for both schools, so the colours keep their meaning.
    totals = {name: describe(students[students[p] == name]) for p in PERSPECTIVES for name in data['names'][p].values()}
    low = data['students'][data['students']['G3'] < 10]
    return {'cells': cells, 'totals': totals, 'all': describe(students), 'largest': int(low.groupby(PERSPECTIVES).size().max())}


def student_dots(data):
    # Give each student's grades, school and profiles, so the page can draw one dot per student.
    columns = ['id', 'school', 'G1', 'G2', 'G3', 'g2_change', 'g3_change'] + PERSPECTIVES
    return json.loads(data['students'][columns].to_json(orient='records'))


# ---------- Grade progression page ----------
def progression_row(students, name, step):
    # Compare the mean grade before and after, and count who went down, stayed the same or went up.
    if step == 'g2':
        before, after, change = students['G1'], students['G2'], students['g2_change']
    else:
        before, after, change = (students['G1'] + students['G2']) / 2, students['G3'], students['g3_change']
    return {'name': name, 'students': len(students),
            'before': round(float(before.mean()), 2), 'after': round(float(after.mean()), 2),
            'change': round(float(change.mean()), 2),
            'down': round(float(100 * (change < 0).mean()), 1), 'same': round(float(100 * (change == 0).mean()), 1),
            'up': round(float(100 * (change > 0).mean()), 1), 'zeros': int((after == 0).sum())}


def progression_page(data, step):
    # Repeat the comparison for every cluster of the three perspectives.
    students = data['students']
    return {'all': progression_row(students, 'All students', step),
            'perspectives': {p: [progression_row(group, name, step) for name, group in students.groupby(p)]
                             for p in PERSPECTIVES}}


# ---------- Student details page ----------
def describe_feature(data, student_id, column, label, unit):
    values = data['records'][column]
    value = values[student_id]
    fact = {'label': label}

    # Compare a number with the mean of all students. The line runs over their range, or from 0 to 20 for grades.
    if pd.api.types.is_numeric_dtype(values):
        low, high = (0, 20) if unit == ' of 20' else (values.min(), values.max())
        fact['value'] = f'{value:g}{unit}'
        fact['compare'] = f'Mean of all students {values.mean():.2f}'
        fact['position'] = float(100 * (value - low) / (high - low))
        fact['mean_position'] = float(100 * (values.mean() - low) / (high - low))
        return fact

    # Compare an answer with the share of students who gave the same one.
    words = profiles.CODES.get(column, {}).get(value, value if column == 'school' else value.replace('_', ' '))
    fact['value'] = words[0].upper() + words[1:]
    fact['compare'] = f'{100 * (values == value).mean():.1f}% of students'

    # Show which answer replaced an unknown one in the clustering.
    if fact['value'] == 'Unknown' and column in profiles.positive_words:
        fact['used'] = profiles.positive_words[column][0 if data['prepared'].loc[student_id, column] == 1 else 1]
    return fact


def student_details(data, student_id):
    student = data['students'].loc[student_id]
    grades = ['G1', 'G2', 'G3']
    return {'id': student_id, 'school': student['school'],
            'grades': [int(student[grade]) for grade in grades],
            'mean_grades': [round(float(data['students'][grade].mean()), 2) for grade in grades],
            'g2_change': float(student['g2_change']), 'g3_change': float(student['g3_change']),
            'profiles': [{**row, **data['support'][row['profile']]}
                         for row in closest_profiles(data, data['prepared'].loc[[student_id]])],
            'features': {group: [describe_feature(data, student_id, *feature) for feature in features]
                         for group, features in profiles.FEATURES.items()}}


# ---------- Early contact page ----------
def contact_list(data, moment, school, meetings):
    students = filter_students(data['students'], {'school': school})
    in_b3 = students['Background'] == 'B3 Academic Vulnerability'

    # More prior failures uses B3 only. G1 below 10 also adds the students with a low G1.
    if moment == 'g1':
        chosen = students[in_b3 | (students['G1'] < 10)]
        chosen = chosen.sort_values(['G1', 'failures', 'id'], ascending=[True, False, True])
        rule = 'Students in B3 or with G1 below 10. The lowest G1 comes first, then more prior failures, then student ID.'
        columns = ['id', 'school', 'failures', 'G1'] + PERSPECTIVES
    else:
        chosen = students[in_b3].sort_values(['failures', 'id'], ascending=[False, True])
        rule = 'Students in B3. More prior failures come first, then student ID. No grade is used.'
        columns = ['id', 'school', 'failures'] + PERSPECTIVES

    # Keep the first students for the number of meetings and add the possible support.
    rows = json.loads(chosen.head(meetings)[columns].to_json(orient='records'))
    for row in rows:
        row['support'] = [data['support'][row[p]]['support'] for p in PERSPECTIVES]
    return {'rule': rule, 'total': len(chosen), 'students': rows}


# ---------- Web server ----------
class Dashboard(BaseHTTPRequestHandler):
    data = None
    slides = None
    files = {'/': ('index.html', 'text/html'), '/style.css': ('style.css', 'text/css'),
             '/app.js': ('app.js', 'text/javascript')}

    # Add the styles, icons and fonts of the Mazer template.
    for name in ['app.css', 'app-dark.css']:
        files['/mazer/css/' + name] = ('mazer/css/' + name, 'text/css')
    for name in ['bootstrap-icons'] + [f'nunito-latin-{weight}-normal' for weight in [300, 400, 600, 700, 800]]:
        files[f'/mazer/fonts/{name}.woff2'] = (f'mazer/fonts/{name}.woff2', 'font/woff2')

    # Add the NOVA IMS logo and the heading font.
    files['/nova/logo-white.png'] = ('nova/logo-white.png', 'image/png')
    files['/nova/space-grotesk-700.woff2'] = ('nova/space-grotesk-700.woff2', 'font/woff2')

    # Add the heat map saved from notebook 02.
    files['/figures/spearman.png'] = ('figures/spearman.png', 'image/png')

    def reply(self, content, kind='application/json', status=200):
        # Send a page file as it is, or turn a Python result into JSON.
        body = content if isinstance(content, bytes) else json.dumps(content).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', f'{kind}; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        # Match each address with one page file or one calculation.
        address = urlparse(self.path)
        query = dict(parse_qsl(address.query))
        if address.path in self.files:
            name, kind = self.files[address.path]
            self.reply((HERE / 'frontend' / name).read_bytes(), kind)
        elif address.path == '/api/form':
            self.reply(self.data['fields'])
        elif address.path == '/api/students':
            self.reply(student_dots(self.data))
        elif address.path == '/api/slides':
            self.reply(self.slides)
        elif address.path == '/api/progression':
            self.reply(progression_page(self.data, query.get('step')))
        elif address.path == '/api/student':
            number = query.get('id', '')
            last = len(self.data['students']) - 1
            if not number.isdecimal() or len(number) > 6 or int(number) > last:
                self.reply({'error': f'Enter a student ID from 0 to {last}'}, status=400)
            else:
                self.reply(student_details(self.data, int(number)))
        elif address.path == '/api/profiles':
            self.reply(profile_page(self.data, query))
        elif address.path == '/api/contact':
            meetings = query.get('meetings', '30')
            if not meetings.isdecimal() or int(meetings) < 1:
                self.reply({'error': 'Enter at least 1 meeting'}, status=400)
            else:
                self.reply(contact_list(self.data, query.get('moment'), query.get('school'), int(meetings)))
        else:
            self.reply({'error': 'Page not found'}, status=404)

    def do_POST(self):
        # Place the student sent by the form and add the support for each profile.
        if self.path != '/api/place':
            return self.reply({'error': 'Page not found'}, status=404)
        try:
            sent = json.loads(self.rfile.read(int(self.headers.get('Content-Length', 0))))
            answers = read_answers(self.data, sent)
        except (ValueError, TypeError) as error:
            return self.reply({'error': str(error)}, status=400)
        self.reply([{**row, **self.data['support'][row['profile']]} for row in place_student(self.data, answers)])

    def log_message(self, *args):
        pass    # Keep the terminal quiet.


def start_server(port=8000):
    # Build the profiles and slides, then listen on this computer only.
    Dashboard.data = profiles.build_data()
    Dashboard.slides = presentation.build_slides(Dashboard.data)
    return ThreadingHTTPServer(('127.0.0.1', port), Dashboard)


if __name__ == '__main__':
    server = start_server()
    print('Dashboard ready at http://127.0.0.1:8000  (press Ctrl+C to stop)')
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('Dashboard stopped')
