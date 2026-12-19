"""Build the student profiles for the dashboard.

The steps and settings are the same as in 03_clustering_analysis.ipynb. backend.py runs them when it starts.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

CSV_FILE = Path(__file__).resolve().parents[3] / 'data/processed/student_data_clean.csv'
SEED = 42
CLOSE_LIMIT = 0.9    # show a second profile when the nearest group is almost as far as the second

# Two-answer features and the order of the education levels.
binary_cols = ['nursery', 'address', 'Pstatus', 'internet', 'famsup', 'schoolsup', 'paid', 'activities']
education_levels = {'None': 0, 'Primary Education': 1, 'Middle School Education': 2,
                    'Secondary Education': 3, 'Higher Education': 4}

# List the inputs of each perspective. Only numerical and ordinal inputs are standardised.
inputs = {'Background': ['age', 'failures', 'parent_edu', 'nursery', 'address', 'Pstatus'],
          'Access': ['famsize', 'famrel', 'traveltime', 'internet', 'famsup', 'schoolsup', 'paid'],
          'Habits': ['freetime', 'goout', 'total_alc', 'studytime', 'absences', 'activities']}
groups = {'Background': 3, 'Access': 4, 'Habits': 4}

# What stands out, the possible support and the first check for each profile.
SUPPORT = pd.DataFrame([
    ['B1 Higher Educational Background',
     'Mean G3 of 12.80, and 32 students still below 10',
     'Regular follow-up of grades',
     'Current grades'],
    ['B2 Lower Educational Background',
     'Parental education of 1.67 and few failures',
     'Information on higher education and study guidance for students and families',
     'Plans after school'],
    ['B3 Academic Vulnerability',
     'Prior failures, and 49.3% below 10',
     'Early meeting with a tutor and help with the subjects failed before',
     'What made the earlier year difficult'],
    ['A1 No Support Constraints',
     'Short journeys, and 59% with family study support',
     'After-school study sessions',
     'Who helps with schoolwork at home'],
    ['A2 Broader Support Network',
     '7.68 other family members on average',
     'A quiet place to study at school',
     'Study space at home'],
    ['A3 Family Relationship Challenges',
     'Relationship rating of 2.29',
     'A private talk with a counsellor',
     'Whether the student wants to talk about it'],
    ['A4 Longer Journeys',
     '46 minutes of travel, and 64% with internet',
     'Sessions during the school day, with printed or offline material',
     'Transport times and internet access'],
    ['H1 Consistent but less Involved',
     '0.19 absences, and 41% in activities',
     'An invitation to clubs or peer tutoring',
     'Interests and available time'],
    ['H2 Intensive Study Habits',
     '614 minutes of study a week',
     'Advice on planning study and rest',
     'Whether the workload feels manageable'],
    ['H3 Limited free time and attendance difficulties',
     '6.47 absences and little free time',
     'Help to catch up and a flexible plan',
     'Reasons for the absences and other duties'],
    ['H4 Frequent Socialising & Higher Alcohol Consumption',
     'Highest going-out and alcohol ratings, and 5.20 absences',
     'Study planning and a confidential talk about health and wellbeing',
     'How the student sees their own routine'],
], columns=['profile', 'stands_out', 'support', 'check']).set_index('profile')

# Labels and units of all 33 features on the student page. The first three groups are the clustering inputs.
FEATURES = {
    'Background': [('age', 'Age', ' years'), ('failures', 'Prior failures', ''), ('Medu', "Mother's education", ''),
                   ('Fedu', "Father's education", ''), ('nursery', 'Attended nursery', ''), ('address', 'Address', ''),
                   ('Pstatus', 'Parents', '')],
    'Access': [('famsize', 'Other family members', ''), ('famrel', 'Family relationship', ' of 5'),
               ('traveltime', 'Travel time', ' min'), ('internet', 'Internet at home', ''),
               ('famsup', 'Family study support', ''), ('schoolsup', 'Extra school support', ''), ('paid', 'Paid lessons', '')],
    'Habits': [('freetime', 'Free time', ' of 5'), ('goout', 'Going out', ' of 5'), ('Dalc', 'Weekday alcohol', ' of 5'),
               ('Walc', 'Weekend alcohol', ' of 5'), ('studytime', 'Weekly study', ' min'), ('absences', 'Absences', ''),
               ('activities', 'Activities', '')],
    'Other': [('school', 'School', ''), ('sex', 'Sex', ''), ('Mjob', "Mother's job", ''), ('Fjob', "Father's job", ''),
              ('reason', 'Reason for choosing the school', ''), ('guardian', 'Guardian', ''),
              ('higher', 'Wants higher education', ''), ('romantic', 'In a relationship', ''), ('health', 'Health', ' of 5'),
              ('G1', 'First grade (G1)', ' of 20'), ('G2', 'Second grade (G2)', ' of 20'), ('G3', 'Final grade (G3)', ' of 20')]}

# Full words for the short codes in the data.
CODES = {'sex': {'F': 'Female', 'M': 'Male', 'U': 'Unknown'}, 'address': {'U': 'Urban', 'R': 'Rural'},
         'Pstatus': {'T': 'Together', 'A': 'Apart', 'U': 'Unknown'}, 'reason': {'home': 'Close to home'}}

# Words for 1 and 0, used when an unknown answer was filled before clustering.
positive_words = {**{column: ('Yes', 'No') for column in binary_cols}, 'address': ('Urban', 'Rural'),
                  'Pstatus': ('Together', 'Apart')}

# Answers shown when the new student form opens. This student is invented.
example = {'age': 18, 'failures': 1, 'mother': 2, 'father': 1, 'nursery': 1, 'address': 0, 'Pstatus': 1,
           'famsize': 4, 'famrel': 4, 'traveltime': 45, 'internet': 0, 'famsup': 1, 'schoolsup': 0, 'paid': 0,
           'freetime': 3, 'goout': 4, 'Dalc': 2, 'Walc': 4, 'studytime': 120, 'absences': 6, 'activities': 0}


def prepare_inputs(student_data):
    # Fill unknown two-answer features with the most frequent answer at each school.
    known = student_data[binary_cols].replace('unknown', np.nan)
    known['Pstatus'] = known['Pstatus'].replace('U', np.nan)
    for school in ['GP', 'MS']:
        rows = student_data['school'] == school
        known.loc[rows] = known.loc[rows].fillna(known.loc[rows].mode().iloc[0])

    # Encode yes, urban and parents together as 1.
    positive = {'address': 'U', 'Pstatus': 'T'}
    prepared = pd.DataFrame({column: known[column].eq(positive.get(column, 'yes')).astype(int) for column in binary_cols})

    # Keep the higher parental education level and fill the two unknown pairs by school.
    parents = pd.concat([student_data['Medu'].map(education_levels), student_data['Fedu'].map(education_levels)], axis=1)
    parent_edu = parents.max(axis=1)
    prepared['parent_edu'] = parent_edu.fillna(parent_edu.groupby(student_data['school']).transform('median'))

    # Cap long times at Q3 + 1.5 x IQR and save the caps for new students.
    caps = {}
    for column in ['studytime', 'traveltime']:
        q1, q3 = student_data[column].quantile([0.25, 0.75])
        caps[column] = q3 + 1.5 * (q3 - q1)
        prepared[column] = student_data[column].clip(upper=caps[column])

    # Add the remaining inputs.
    prepared[['age', 'failures', 'famsize', 'famrel', 'freetime', 'goout']] = student_data[
        ['age', 'failures', 'famsize', 'famrel', 'freetime', 'goout']]
    prepared['total_alc'] = student_data['Dalc'] + student_data['Walc']
    prepared['absences'] = np.log1p(student_data['absences'])
    return prepared, caps


# Scale the inputs and fit K-Means, keeping both for new students.
def fit_perspective(data, perspective):
    columns = inputs[perspective]
    scaler = StandardScaler().fit(data[columns])
    for i, column in enumerate(columns):
        if column in binary_cols:
            scaler.mean_[i], scaler.scale_[i] = 0, 1    # leave two-answer inputs at 0 and 1
        if column == 'address':
            scaler.scale_[i] = 1 / np.sqrt(2)    # same distance as the separate urban and rural columns of the notebook
    model = KMeans(n_clusters=groups[perspective], n_init=20, random_state=SEED)
    model.fit(scaler.transform(data[columns]))
    return scaler, model


def form_fields():
    # Describe the form fields. Two-answer fields use 0 and 1, as in the models.
    yes_no = [[1, 'Yes'], [0, 'No']]
    levels = [[value, label] for label, value in education_levels.items()]
    rating = [[value, str(value)] for value in range(1, 6)]
    fields = [('age', 'Age', 15, 22), ('failures', 'Prior failures (0 to 3)', 0, 3), ('mother', "Mother's education", levels),
              ('father', "Father's education", levels), ('nursery', 'Attended nursery', yes_no),
              ('address', 'Address', [[1, 'Urban'], [0, 'Rural']]), ('Pstatus', 'Parents', [[1, 'Together'], [0, 'Apart']]),
              ('famsize', 'Other family members', 1, 20), ('famrel', 'Family relationship (1 to 5)', rating),
              ('traveltime', 'Travel time (minutes)', 0, 300), ('internet', 'Internet at home', yes_no),
              ('famsup', 'Family study support', yes_no), ('schoolsup', 'Extra school support', yes_no),
              ('paid', 'Paid lessons', yes_no), ('freetime', 'Free time (1 to 5)', rating),
              ('goout', 'Going out (1 to 5)', rating), ('Dalc', 'Weekday alcohol (1 to 5)', rating),
              ('Walc', 'Weekend alcohol (1 to 5)', rating), ('studytime', 'Weekly study (minutes)', 0, 3000),
              ('absences', 'Absences', 0, 100), ('activities', 'Activities', yes_no)]
    form = []
    for name, label, *limits in fields:
        field = {'name': name, 'label': label, 'value': example[name]}
        field.update({'options': limits[0]} if len(limits) == 1 else {'min': limits[0], 'max': limits[1]})
        form.append(field)
    return form


def build_data():
    # Load the clean data made by 01_data_preprocessing.ipynb.
    if not CSV_FILE.is_file():
        raise FileNotFoundError('Run 01_data_preprocessing.ipynb first to create the clean data.')
    student_data = pd.read_csv(CSV_FILE, index_col='student_row_id', keep_default_na=False, na_values=[''])
    prepared, caps = prepare_inputs(student_data)

    # Fit the three models and find the mean of every input in each group.
    models, means = {}, {}
    for perspective in inputs:
        models[perspective] = fit_perspective(prepared, perspective)
        means[perspective] = prepared.groupby(models[perspective][1].labels_).mean()

    # Name the groups from the input that defines them, as in 03_clustering_analysis.ipynb.
    b, a, h = means['Background'], means['Access'], means['Habits']
    names = {'Background': {b['parent_edu'].idxmax(): 'B1 Higher Educational Background',
                            b['parent_edu'].idxmin(): 'B2 Lower Educational Background',
                            b['failures'].idxmax(): 'B3 Academic Vulnerability'},
             'Access': {a['famsize'].idxmin(): 'A1 No Support Constraints',
                        a['famsize'].idxmax(): 'A2 Broader Support Network',
                        a['famrel'].idxmin(): 'A3 Family Relationship Challenges',
                        a['traveltime'].idxmax(): 'A4 Longer Journeys'},
             'Habits': {h['absences'].idxmin(): 'H1 Consistent but less Involved',
                        h['studytime'].idxmax(): 'H2 Intensive Study Habits',
                        h['freetime'].idxmin(): 'H3 Limited free time and attendance difficulties',
                        h['total_alc'].idxmax(): 'H4 Frequent Socialising & Higher Alcohol Consumption'}}
    profiles = pd.DataFrame({p: pd.Series(models[p][1].labels_, index=prepared.index).map(names[p]) for p in inputs})

    # Stop if the group sizes are not the ones in 03_clustering_analysis.ipynb.
    sizes = [size for p in inputs for size in profiles[p].value_counts().sort_index()]
    if sizes != [328, 246, 75, 231, 202, 99, 117, 201, 106, 179, 163]:
        raise ValueError('The group sizes do not match 03_clustering_analysis.ipynb.')

    # Keep only the columns the dashboard needs for each student.
    students = student_data[['school', 'failures', 'absences', 'studytime', 'G1', 'G2', 'G3']].join(profiles)
    students.insert(0, 'id', students.index)

    # Measure the two grade changes: G1 to G2, and the average of G1 and G2 to G3.
    students['g2_change'] = students['G2'] - students['G1']
    students['g3_change'] = students['G3'] - (students['G1'] + students['G2']) / 2
    return {'models': models, 'names': names, 'inputs': inputs, 'caps': caps, 'close_limit': CLOSE_LIMIT,
            'records': student_data, 'prepared': prepared, 'students': students, 'fields': form_fields(), 'support': SUPPORT.to_dict(orient='index')}
