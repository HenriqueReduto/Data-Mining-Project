"""Build the slides of the Overview page.

The slides summarise 01_data_preprocessing.ipynb, 02_data_exploration.ipynb and 03_clustering_analysis.ipynb.
Counts, means, medians and silhouettes are calculated from the data with the steps of the notebooks.
The correlation heat map is the saved figure of notebook 02.
The stability scores are copied from the saved results of notebook 03, because they need thousands of model fits.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.metrics import silhouette_samples
import profiles

RAW_FILE = Path(__file__).resolve().parents[1] / 'data/raw/student_data.csv'
RATINGS = ['famrel', 'freetime', 'goout', 'Dalc', 'Walc', 'health']
YES_NO = ['schoolsup', 'famsup', 'paid', 'activities', 'nursery', 'higher', 'internet', 'romantic']
CATEGORIES = ['sex', 'address', 'Pstatus', 'Mjob', 'Fjob', 'reason', 'guardian']


def bar(label, value, text, note='', strong=False):
    # One bar of a chart. A strong bar is drawn in blue and the others in grey.
    return {'label': label, 'value': float(value), 'text': text, 'note': note, 'strong': bool(strong)}


def signed(value, decimals=2):
    # Write a number with a real minus sign.
    return f'{value:.{decimals}f}'.replace('-', '−')


# ---------- Notebook 01 ----------
def preprocessing_slides(raw):
    slides = []
    missing = raw.isna().sum()
    share = missing / len(raw) * 100

    # Missing values per feature, and students with a gap outside failures and absences.
    other_gaps = raw.drop(columns=['failures', 'absences']).isna().any(axis=1).sum()
    largest = share.sort_values(ascending=False, kind='stable').head(12)
    slides.append({
        'title': 'Failures and absences hold most of the missing values',
        'text': [f'The data has {len(raw)} students, {raw.shape[1]} features and {raw.duplicated().sum()} duplicates.',
                 'Every other feature misses less than 5% of its answers. Age and the 3 grades are complete.',
                 f'{other_gaps} students ({other_gaps / len(raw):.1%}) miss at least one other answer, so dropping incomplete rows would remove half of the data.'],
        'source': 'Notebook 01, sections 1 and 2',
        'panels': [{'title': 'Missing values, 12 features with the most (%)', 'max': 100, 'bars': [
            bar(name, value, f'{value:.1f}%', strong=name in ['failures', 'absences']) for name, value in largest.items()]}]})

    # The treatment of each type of feature. A family size of 0 is impossible, so it counts as missing.
    zero_size = (raw['famsize'] == 0).sum()
    slides.append({
        'title': 'Each gap was filled in a way that fits the feature',
        'text': ['Failures and absences contain no zeros at all, so a blank most likely means none. The data source does not confirm this.'],
        'source': 'Notebook 01, sections 3 to 6',
        'table': {'head': ['Features', 'Missing', 'Filled with', 'Reason'], 'rows': [
            ['Failures, absences', f"{missing['failures']} and {missing['absences']}", '0', 'A blank most likely means none'],
            ['Study time', str(missing['studytime']), 'Median of the school', 'GP students study more than MS students'],
            ['Travel time', str(missing['traveltime']), 'Median of the school and address', 'Rural students travel longer'],
            ['Family size', f"{missing['famsize'] + zero_size}, with {zero_size} zeros", 'Median of the parental status', 'Families are smaller when parents live apart'],
            ['6 ratings', f'{missing[RATINGS].min()} to {missing[RATINGS].max()} each', 'Median of the rating', 'Always a valid answer from 1 to 5'],
            ['Parental education', f"{missing['Medu']} and {missing['Fedu']}", 'Unknown', 'A guess could give the wrong level'],
            ['Categories and yes/no answers', f'{missing[CATEGORIES + YES_NO].min()} to {missing[CATEGORIES + YES_NO].max()} each', 'Unknown', 'Nothing else in the record gives the answer'],
            ['School', str(missing['school']), 'GP', 'Only 1 student, and GP is the larger school']]}})

    # Medians of the recorded values in the groups that were used to fill the gaps.
    sizes = raw[raw['famsize'] >= 1].groupby('Pstatus')['famsize'].median()
    study = raw.groupby('school')['studytime'].median()
    travel = raw.groupby(['school', 'address'])['traveltime'].median()
    places = {'R': 'rural', 'U': 'urban'}
    slides.append({
        'title': 'Medians were taken from similar students',
        'text': ['One median for everyone would hide clear differences between groups, so these gaps get the median of their own group.',
                 'Medians are used because a few students report very high values.',
                 f"{(raw['Pstatus'].isna() & ~(raw['famsize'] >= 1)).sum()} students have no family size and no parental status. They get the median of all recorded sizes ({raw.loc[raw['famsize'] >= 1, 'famsize'].median():.0f})."],
        'source': 'Notebook 01, sections 3.2 to 3.4',
        'panels': [
            {'title': 'Study time (median minutes a week)', 'max': 250, 'bars': [bar(name, value, f'{value:g}', strong=name == 'GP') for name, value in study.items()]},
            {'title': 'Travel time (median minutes)', 'max': 30, 'bars': [bar(f'{school} {places[address]}', value, f'{value:g}', strong=address == 'R') for (school, address), value in travel.items()]},
            {'title': 'Family size without the student (median)', 'max': 6, 'bars': [bar({'A': 'Parents apart', 'T': 'Parents together'}[name], value, f'{value:g}', strong=name == 'T') for name, value in sizes.items()]}]})

    # Values that looked wrong, checked after study time was filled as in the notebook.
    filled = raw['studytime'].fillna(raw['school'].map(study))
    low, high = filled.quantile([0.25, 0.75])
    whisker = high + 1.5 * (high - low)
    grades = raw[['G1', 'G2', 'G3']]
    slides.append({
        'title': 'Unusual values were kept unless they were impossible',
        'text': ['Only a family size of 0 was changed. The feature does not count the student, so the smallest valid size is 1.',
                 'The other values are rare but possible, so they stay as recorded.'],
        'source': 'Notebook 01, sections 3 and 7.2',
        'table': {'head': ['Value', 'Students', 'Decision', 'Reason'], 'rows': [
            ['Family size of 0', str(zero_size), 'Set to missing, then filled', 'Impossible'],
            ['Family size of 1 with parents together', str(((raw['famsize'] == 1) & (raw['Pstatus'] == 'T')).sum()), 'Kept', 'Parents can live apart because of work'],
            ['Study time of 0', str((raw['studytime'] == 0).sum()), 'Kept', '2 of them finished with 15 and 16'],
            [f'Study time above {whisker:.0f} minutes', str((filled > whisker).sum()), 'Kept', 'About 9 hours a week is possible'],
            ['Travel time of 0', str((raw['traveltime'] == 0).sum()), 'Kept', 'Some students live next to the school'],
            ['At least one grade of 0', str((grades == 0).any(axis=1).sum()), 'Kept', f"{(raw['G3'] == 0).sum()} of them end at 0 and most likely left"]]}})

    # The same two scatterplots as the notebook, with the same small offsets.
    rng = np.random.default_rng(42)
    plots = []
    for x, y in [('G1', 'G2'), ('G2', 'G3')]:
        left, up = rng.uniform(-0.25, 0.25, len(raw)), rng.uniform(-0.25, 0.25, len(raw))
        plots.append({'x': x, 'y': y, 'points': [[round(a, 2), round(b, 2), int(zero)] for a, b, zero in zip(raw[x] + left, raw[y] + up, (raw[x] == 0) | (raw[y] == 0))]})
    slides.append({
        'title': 'Each grade follows the one before',
        'text': ['Students who do well in one period mostly do well in the next. G3 follows G2 more closely than G2 follows G1.',
                 f"Points in red have a grade of 0. {(raw['G3'] == 0).sum()} students end with a G3 of 0, and all zeros are kept."],
        'source': 'Notebook 01, section 7.2', 'scatter': plots})
    return slides


# ---------- Notebook 02 ----------
def exploration_slides(clean):
    slides = []
    schools = ['GP', 'MS']

    # Add the two grade differences, then compare all numerical features and the ordered education levels.
    numbers = clean.drop(columns='student_row_id').select_dtypes('number').copy()
    for column in ['Medu', 'Fedu']:
        numbers[column] = clean[column].map(profiles.education_levels)
    numbers['G2_difference'] = clean['G2'] - clean['G1']
    numbers['G3_difference'] = clean['G3'] - (clean['G1'] + clean['G2']) / 2
    table = numbers.corr(method='spearman')
    slides.append({
        'title': 'Past failures go with lower grades, but say little about grade changes',
        'text': [f"Previous failures have the strongest link with G3 outside the grades ({signed(table.loc['failures', 'G3'])}), but almost none with the 2 grade changes ({signed(table.loc['failures', 'G2_difference'])} and {signed(table.loc['failures', 'G3_difference'])}).",
                 f"G2 and G3 have the strongest correlation ({table.loc['G2', 'G3']:.2f}). The 2 parents' education levels ({table.loc['Medu', 'Fedu']:.2f}) and the 2 alcohol ratings ({table.loc['Dalc', 'Walc']:.2f}) also rise together.",
                 'G2_difference is G2 minus G1. G3_difference is G3 minus the average of G1 and G2.'],
        'source': 'Notebook 02, sections 1 and 2.1. Spearman correlations',
        'image': {'file': 'figures/spearman.png', 'text': 'Heat map of the Spearman correlations from notebook 02'}})

    # Mean G3 by school, previous failures and the highest known level of the 2 parents.
    def mean_bars(groups, labels, strong):
        table = clean.groupby(groups)['G3'].agg(['mean', 'count'])
        return [bar(label, table.loc[key, 'mean'], f"{table.loc[key, 'mean']:.2f}", f"{table.loc[key, 'count']:.0f} students", key == strong) for key, label in labels.items()]

    parent = numbers[['Medu', 'Fedu']].max(axis=1)
    levels = {1: 'Primary', 2: 'Middle school', 3: 'Secondary', 4: 'Higher'}
    plans = clean['higher'].eq('yes').groupby(parent).mean() * 100
    slides.append({
        'title': 'Final grades differ by school, previous failures and parental education',
        'text': ['Grades are lower at MS and for students with previous failures. The failure pattern holds at both schools.',
                 f'Grades rise with the education of the parents, and so does the share planning higher education, from {plans[1]:.1f}% to {plans[4]:.1f}%.',
                 f'The group with 0 failures includes the blanks filled with 0. {(parent == 0).sum()} student with no parental education and {parent.isna().sum()} with unknown levels are left out.'],
        'source': 'Notebook 02, sections 3.1, 3.3 and 4.2',
        'panels': [
            {'title': 'Mean G3 by school', 'max': 16, 'bars': mean_bars(clean['school'], {school: school for school in schools}, 'GP')},
            {'title': 'Mean G3 by previous failures', 'max': 16, 'bars': mean_bars(clean['failures'], {number: str(number) for number in range(4)}, 0)},
            {'title': 'Mean G3 by parental education', 'max': 16, 'bars': mean_bars(parent, levels, 4)}]})

    # Share of students with each kind of support, and median travel time by school and residence.
    support = {'internet': 'Internet', 'famsup': 'Family support', 'schoolsup': 'School support', 'paid': 'Paid lessons'}
    reach = {name: clean[name].eq('yes').mean() * 100 for name in support}
    travel = clean.groupby(['school', 'address'])['traveltime'].median()
    links = {'All': clean, **{school: clean[clean['school'] == school] for school in schools}}
    links = {name: group['traveltime'].corr(group['G3'], method='spearman') for name, group in links.items()}
    slides.append({
        'title': 'School support reaches few students, and rural students travel longer',
        'text': [f"Family support reaches {reach['famsup']:.1f}% of students, but school support only {reach['schoolsup']:.1f}%.",
                 'Rural students have the longer median journey at both schools.',
                 f"Travel time has only a weak correlation with G3 ({signed(links['All'], 3)}), and it is {signed(links['GP'], 3)} at GP and +{links['MS']:.3f} at MS. It helps to understand access, not to explain lower grades."],
        'source': 'Notebook 02, sections 5.1 and 5.2. Shares use all 649 students',
        'panels': [
            {'title': 'Students with each kind of support (%)', 'max': 100, 'bars': [bar(label, reach[name], f'{reach[name]:.1f}%', strong=name == 'schoolsup') for name, label in support.items()]},
            {'title': 'Median travel time (minutes)', 'max': 30, 'bars': [bar(f'{school} {word}', travel[(school, address)], f'{travel[(school, address)]:g}', strong=address == 'R')
                                                                     for school in schools for address, word in [('R', 'rural'), ('U', 'urban')]]}]})

    # Findings of the last section of the notebook, with what they cannot show.
    slides.append({
        'title': 'Main findings of the exploration', 'text': [], 'source': 'Notebook 02, sections 5.1 and 7',
        'columns': [
            {'title': 'What we found', 'items': ['Previous failures go with lower grades at both schools, but say little about grade changes.',
                                                'Students with more educated parents tend to have higher grades and more often plan higher education.',
                                                'School support and paid lessons reach few students.']},
            {'title': 'What it does not show', 'items': ['Longer journeys do not establish a cause of lower grades.', 'More study time does not guarantee better grades or improvement.',
                                                       'These are links between answers and grades, so they cannot show causes.']}]})
    return slides


# ---------- Notebook 03 ----------
# Names of the 19 inputs and how their means are shown. A share is the percentage of students with that answer.
LABELS = {
    'Background': {'age': ('Age', '2'), 'failures': ('Previous failures', '2'), 'parent_edu': ('Parental education (0 to 4)', '2'),
                   'nursery': ('Attended nursery', '%'), 'address': ('Urban address', '%'), 'Pstatus': ('Parents together', '%')},
    'Access': {'famsize': ('Family size without the student', '2'), 'famrel': ('Family relationship (1 to 5)', '2'), 'traveltime': ('Travel time (minutes)', '2'),
               'internet': ('Internet at home', '%'), 'famsup': ('Family study support', '%'), 'schoolsup': ('School support', '%'), 'paid': ('Paid lessons', '%')},
    'Habits': {'freetime': ('Free time (1 to 5)', '2'), 'goout': ('Going out (1 to 5)', '2'), 'total_alc': ('Alcohol ratings added (2 to 10)', '2'),
               'studytime': ('Study time (minutes a week)', '2'), 'absences': ('Absences', '2'), 'activities': ('In activities', '%')}}

# Mean agreement (ARI) of 100 refits on 80% of the students, for 2 to 8 groups. Saved results of notebook 03.
STABILITY = {'Background': [0.762, 0.989, 0.900, 0.854, 0.843, 0.798, 0.866],
             'Access': [0.700, 0.567, 0.947, 0.829, 0.796, 0.662, 0.749],
             'Habits': [0.897, 0.730, 0.640, 0.731, 0.668, 0.672, 0.585]}

# Silhouette, mean ARI and lowest ARI of each method. Saved results of notebook 03, section 4.2.
METHODS = [('Background', 'K-Means', 0.282, 0.989, 0.948), ('Background', 'Ward', 0.228, 0.537, 0.190), ('Background', 'K-Prototypes', 0.281, 0.990, 0.937),
           ('Access', 'K-Means', 0.233, 0.947, 0.832), ('Access', 'Ward', 0.166, 0.409, 0.118), ('Access', 'K-Prototypes', 0.233, 0.935, 0.823),
           ('Habits', 'K-Means', 0.178, 0.640, 0.350), ('Habits', 'Spectral', 0.173, 0.873, 0.486), ('Habits', 'K-Prototypes', 0.178, 0.804, 0.381)]


def selection_slides(data):
    clean, caps = data['records'], data['caps']
    inputs = {p: ', '.join(label.split(' (')[0].lower() for label, _ in LABELS[p].values()) for p in LABELS}
    slides = [{
        'title': 'Each perspective answers its own question',
        'text': [f"{sum(len(LABELS[p]) for p in LABELS)} inputs come from 21 of the 33 features. No input is used in more than one perspective.",
                 "The 2 parents' education levels become the highest known level, and the 2 alcohol ratings are added together."],
        'source': 'Notebook 03, section 0.2',
        'table': {'head': ['Perspective', 'Inputs', 'What it describes'], 'plain': True, 'rows': [
            [f'<b>{p}</b>', f'{len(LABELS[p])}: {inputs[p]}', purpose] for p, purpose in [
                ('Background', 'Age, earlier schooling, residence, parental education and whether the parents live together'),
                ('Access', 'Possible barriers to access and the help already available at home, at school or in paid lessons'),
                ('Habits', 'Attendance, study routine, free time and participation')]]}}]

    # Features outside the models, with the reasons of the notebook.
    slides.append({
        'title': 'Grades and school stay outside the models',
        'text': ['Grades are only compared with the groups after the clustering, so they cannot shape the groups.'],
        'source': 'Notebook 03, sections 0.2 and 1.5',
        'table': {'head': ['Left out', 'Reason'], 'plain': True, 'rows': [[f'<b>{name}</b>', reason] for name, reason in [
            ('G1, G2, G3', 'Keep the grades independent of the clusters'),
            ('School', 'Use the same definition of each profile at GP and MS'),
            ('Sex, guardian', 'Neither tells us what help a student needs or receives'),
            ("Parents' jobs", 'A test with both jobs added moved 0 students to another Background group'),
            ('Reason for choosing the school', 'Describes a past preference. Address and travel time describe the situation now'),
            ('Higher education plans, health', 'Describe the student, not circumstances or routines a school can act on'),
            ('Romantic relationship', 'Says little about routines. Going out and activities describe them directly')]]}})

    # Count the unknown answers of the two-answer inputs and the times above each limit.
    unknown = clean[profiles.binary_cols].replace('Unknown', 'unknown').eq('unknown').sum()
    unknown['Pstatus'] = clean['Pstatus'].eq('U').sum()
    above = {column: (clean[column] > caps[column]).sum() for column in caps}
    slides.append({
        'title': 'The inputs were prepared so that one scale does not dominate',
        'text': ['K-Means compares distances, so a feature in minutes would otherwise count far more than a rating from 1 to 5.',
                 'These changes are made in a copy for the models. The clean data stays the same.'],
        'source': 'Notebook 03, sections 0.2 to 0.4 and 3.1',
        'table': {'head': ['Inputs', 'Preparation', 'Why'], 'plain': True, 'rows': [[f'<b>{name}</b>', step, reason] for name, step, reason in [
            ('Two-answer inputs', f'{unknown.min()} to {unknown.max()} unknown answers each, filled with the most frequent answer of the school. Then 0 or 1', 'K-Means needs a number for every student'),
            ('Study time', f"Limited to {caps['studytime']:g} minutes ({above['studytime']} students above)", 'A few very high values would pull the groups'),
            ('Travel time', f"Limited to {caps['traveltime']:g} minutes ({above['traveltime']} students above)", 'The same reason'),
            ('Absences', 'Logarithm of 1 + absences', 'Reduces the effect of high counts'),
            ('Numbers and ratings', 'Standardised to mean 0 and standard deviation 1', 'Gives them the same weight')]]}})
    return slides


def profile_table(data, perspective, strong):
    # Show the mean of every input in original units. The values that explain a name are bold.
    values = data['prepared'][list(LABELS[perspective])].copy()
    for column in ['studytime', 'traveltime', 'absences']:
        if column in values:
            values[column] = data['records'][column]
    groups = data['students'][perspective]
    means = values.groupby(groups).mean()
    write = lambda value, kind: f'{100 * value:.0f}%' if kind == '%' else f'{value:.2f}'
    rows = []
    for column, (label, kind) in LABELS[perspective].items():
        cells = [f'<b>{write(means.loc[name, column], kind)}</b>' if column in strong[name[:2]] else write(means.loc[name, column], kind) for name in means.index]
        rows.append([label, *cells, write(values[column].mean(), kind)])
    rows.append(['Students', *[str((groups == name).sum()) for name in means.index], str(len(groups))])
    return {'head': ['Mean or share', *means.index, 'All students'], 'plain': True, 'dense': True, 'rows': rows}


def clustering_slides(data):
    students, slides = data['students'], []
    names = {p: sorted(data['names'][p].values()) for p in LABELS}

    # Stability of each number of groups. The selected number is blue.
    slides.append({
        'title': 'K-Means gives 3 Background, 4 Access and 4 Habits groups',
        'text': ['Each model was fitted again on 100 samples of 80% of the students. A score of 1 means the students always end up in the same groups.',
                 'The selected numbers are the most stable for Background and Access. 2 Background groups are better separated (silhouette 0.385 against 0.282), but 3 keep the students with previous failures apart from parental education.',
                 'For Habits, 4 groups are less stable than 2, 3, 5, 6 or 7. We keep them because they describe the routines in more detail.'],
        'source': 'Notebook 03, sections 1.2, 2.2 and 3.2',
        'panels': [{'title': f'{p}: stability by number of groups', 'max': 1.1, 'bars': [
            bar(f'{k} groups', score, f'{score:.3f}', strong=k == profiles.groups[p]) for k, score in enumerate(STABILITY[p], 2)]} for p in LABELS]})

    # The comparison table of the notebook.
    slides.append({
        'title': 'Other methods support Background and Access more than Habits',
        'text': ['K-Means is much more stable than Ward in Background and Access, and K-Prototypes gives almost the same groups.',
                 'In Habits, Spectral and K-Prototypes are more stable than K-Means, so these groups are the least certain.'],
        'source': 'Notebook 03, section 4.2. K-Prototypes uses 20 samples and the other methods 100',
        'table': {'head': ['Perspective', 'Method', 'Silhouette', 'Mean stability (ARI)', 'Lowest stability (ARI)'], 'plain': True, 'compact': True, 'rows': [
            [f'<b>{p}</b>' if method == 'K-Means' else '', f'<b>{method}</b>' if method == 'K-Means' else method, f'{a:.3f}', f'{b:.3f}', f'{c:.3f}'] for p, method, a, b, c in METHODS]}})

    # One slide per perspective with the profile means behind the names.
    slides.append({
        'title': 'Background: parental education and previous failures separate the groups',
        'text': ['B1 and B2 have the highest and lowest parental education. B3 has the most previous failures and the oldest students.',
                 'The names describe past difficulties and education levels. They are not a diagnosis or a prediction.'],
        'source': 'Notebook 03, section 1.5',
        'table': profile_table(data, 'Background', {'B1': ['parent_edu'], 'B2': ['parent_edu'], 'B3': ['age', 'failures']})})
    slides.append({
        'title': 'Access: family size, family relationship and travel time separate the groups',
        'text': ['A1 has small families, good relationships and short journeys. A2 has the largest families and the most family study support. A3 has the lowest relationship rating, and A4 the longest journeys.',
                 'A large family does not prove that a student has a support network, and A1 students can still face barriers.'],
        'source': 'Notebook 03, section 2.5',
        'table': profile_table(data, 'Access', {'A1': ['famsize', 'famrel', 'traveltime'], 'A2': ['famsize', 'famsup'], 'A3': ['famrel'], 'A4': ['traveltime']})})
    slides.append({
        'title': 'Habits: study time, absences, free time and going out separate the groups',
        'text': ['H1 has almost no absences but the lowest participation. H2 studies the most. H3 has the least free time and the most absences. H4 goes out the most and has the highest alcohol ratings.',
                 'Study time does not measure how well students study, and the alcohol ratings are not amounts.'],
        'source': 'Notebook 03, section 3.5',
        'table': profile_table(data, 'Habits', {'H1': ['absences', 'activities'], 'H2': ['studytime'], 'H3': ['freetime', 'absences'], 'H4': ['goout', 'total_alc']})})

    # Share of the spread of each input that the groups explain, and students closer to another group.
    captured, negative = {}, {}
    for p in LABELS:
        columns = data['inputs'][p]
        scaler, model = data['models'][p]
        matrix = pd.DataFrame(scaler.transform(data['prepared'][columns]), columns=columns, index=students.index)
        within = (matrix - matrix.groupby(students[p]).transform('mean')).pow(2).sum()
        captured[p] = 100 * (1 - within / (matrix - matrix.mean()).pow(2).sum())
        below = pd.Series(silhouette_samples(matrix.to_numpy(), model.labels_) < 0, index=students.index)
        negative[p] = below.groupby(students[p]).agg(['sum', 'mean'])
    slides.append({
        'title': 'A few inputs shape most of the groups',
        'text': ['The bars show how much of the differences in each input the groups explain. The inputs above 50% are blue.',
                 'Two-answer inputs such as paid lessons and family support explain little, so the answers of the student matter more than the cluster name when support is planned.'],
        'source': 'Notebook 03, section 4.1',
        'panels': [{'title': f'{p} (%)', 'max': 100, 'bars': [bar(LABELS[p][name][0].split(' (')[0].replace(' without the student', ''), value, f'{value:.1f}%', strong=value > 50)
                                                             for name, value in captured[p].sort_values(ascending=False).items()]} for p in LABELS]})
    total = sum(int(table['sum'].sum()) for table in negative.values())
    slides.append({
        'title': 'Some groups overlap, mainly B3, A3, A4 and H4',
        'text': ['A negative silhouette means that a student is on average closer to another group than to their own.',
                 f"It happens {total} times in the 3 models: {', '.join(f'{int(negative[p]['sum'].sum())} in {p}' for p in LABELS)}. The groups are summaries, not fixed types of students."],
        'source': 'Notebook 03, sections 1.6, 2.6 and 3.6',
        'panels': [{'title': f'{p}: negative silhouettes (%)', 'max': 25, 'bars': [bar(name[:2], row['mean'] * 100, f"{row['mean'] * 100:.1f}%", f"{row['sum']:.0f} students", row['mean'] > 0.1)
                                                                                for name, row in negative[p].iterrows()]} for p in LABELS]})

    # Grades and schools, compared only after the groups were fixed.
    g3 = {p: students.groupby(p)['G3'].mean() for p in LABELS}
    slides.append({
        'title': 'B3 has the lowest final grades of all groups',
        'text': [f"The mean G3 is {g3['Background'].iloc[2]:.2f} in B3, against {students['G3'].mean():.2f} for all students.",
                 f"In Habits, H2 has the highest mean ({g3['Habits'].iloc[1]:.2f}) and H4 the lowest ({g3['Habits'].iloc[3]:.2f}). The Access groups are closer to each other.",
                 'Grades were not used to build the groups. These differences describe the students and do not show causes.'],
        'source': 'Notebook 03, sections 1.7, 2.7 and 3.7',
        'panels': [{'title': f'{p}: mean G3', 'max': 17, 'bars': [bar(name[:2], value, f'{value:.2f}', f'{(students[p] == name).sum()} students', name[:2] == 'B3') for name, value in g3[p].items()]} for p in LABELS]})
    shares = pd.concat([pd.crosstab(students[p], students['school'], normalize='columns') * 100 for p in LABELS])
    slides.append({
        'title': 'MS has a larger share of students in B3 and A4',
        'text': [f"B3 holds {shares.loc[names['Background'][2], 'MS']:.1f}% of the MS students and {shares.loc[names['Background'][2], 'GP']:.1f}% of the GP students. A4 holds {shares.loc[names['Access'][3], 'MS']:.1f}% and {shares.loc[names['Access'][3], 'GP']:.1f}%.",
                 'Every percentage uses all students of that school, so the 2 schools can be compared.'],
        'source': 'Notebook 03, sections 1.7, 2.7 and 3.7',
        'table': {'head': ['Cluster', 'Students', 'GP', 'MS'], 'plain': True, 'compact': True, 'rows': [
            [name if name[:2] not in ('B3', 'A4') else f'<b>{name}</b>', str((students[p] == name).sum()), *[f'<b>{shares.loc[name, school]:.1f}%</b>' if name[:2] in ('B3', 'A4') else f'{shares.loc[name, school]:.1f}%' for school in ['GP', 'MS']]]
            for p in LABELS for name in names[p]]}})

    # Conclusion and limitations of section 4.
    slides.append({
        'title': 'What the clustering tells us and what limits it', 'text': [], 'source': 'Notebook 03, section 4.2',
        'columns': [
            {'title': 'Conclusion', 'items': ['3 separate views give 3 Background, 4 Access and 4 Habits groups.', 'Background and Access groups are more stable than Habits groups.',
                                            'K-Prototypes gives almost the same Background and Access groups as K-Means.']},
            {'title': 'Limitations', 'items': ['The result depends on the chosen inputs and on how missing values were filled.', 'Blank failures and absences were read as 0, and very long times were limited.',
                                             'Stable groups do not prove that these are real types of students, and grade differences do not show causes.']}]})

    # The same suggestions as on the Profiles page and in section 5 of the notebook.
    slides.append({
        'title': 'Intervention strategies',
        'text': ["Each cluster suggests one type of support, but the student's own answers come first.", 'Support is voluntary and open to everyone. These strategies have not been tested.'],
        'source': 'Notebook 03, section 5',
        'table': {'head': ['Cluster', 'Possible support'], 'plain': True, 'compact': True, 'rows': [
            [f'<b>{name}</b>', data['support'][name]['support']] for p in LABELS for name in names[p]]}})

    # B3 in every combination of Access and Habits: low final grades and the two mean grade changes.
    b3 = students[students['Background'] == names['Background'][2]].assign(low=lambda table: table['G3'] < 10)
    cells = b3.groupby(['Access', 'Habits']).agg(students=('id', 'size'), low=('low', 'sum'), share=('low', 'mean'),
                                                 g2_change=('g2_change', 'mean'), g3_change=('g3_change', 'mean')).reset_index()

    # The combinations that need support the most: 5 or more students, and at least half of them below 10.
    cells['most'] = (cells['students'] >= 5) & (cells['share'] >= 0.5)
    most = cells[cells['most']].sort_values(['share', 'students'], ascending=False)
    change = lambda value: ('+' if round(value, 2) > 0 else '') + signed(value)

    def b3_map(title, column):
        # The colour is strongest at the largest count, or from 1 grade point up or down as on the Profiles page.
        result = []
        for _, row in cells.iterrows():
            low = column == 'low'
            part = row['low'] / cells['low'].max() if low else min(abs(row[column]), 1)
            result.append({'row': row['Access'][:2], 'column': row['Habits'][:2], 'main': str(row['low']) if low else change(row[column]),
                           'note': f"of {row['students']}" if low else f"n = {row['students']}", 'part': round(100 * part),
                           'down': bool(not low and row[column] < 0), 'most': bool(row['most'])})
        return {'title': title, 'change': column != 'low', 'cells': result}

    slides.append({
        'title': f"In B3, {len(most)} combinations hold {most['low'].sum()} of the {b3['low'].sum()} students below 10",
        'text': ['The rows are the Access groups and the columns are the Habits groups. Blue changes are gains and red changes are losses.',
                 'The outlined combinations need support the most: they have at least 5 students, and at least half of them finished below 10.',
                 'All of these groups are small, so a few students can change the numbers a lot.'],
        'source': f'B3 Academic Vulnerability, {len(b3)} students. Same heat maps as on the Profiles page',
        'maps': {'rows': [name[:2] for name in names['Access']], 'columns': [name[:2] for name in names['Habits']], 'list': [
            b3_map('Final grade below 10 (students)', 'low'), b3_map('G1 to G2 (mean change)', 'g2_change'), b3_map('AVG (G1, G2) to G3 (mean change)', 'g3_change')]}})
    slides.append({
        'title': 'Support for the B3 combinations that need it the most',
        'text': [f"All {most['students'].sum()} students start with the B3 support: {data['support'][names['Background'][2]]['support'][0].lower() + data['support'][names['Background'][2]]['support'][1:]}. The support below is then added. These strategies have not been tested."],
        'source': 'Combinations from the previous slide, support from notebook 03, section 5',
        'table': {'head': ['B3 combined with', 'Below 10', 'G1 to G2', 'AVG to G3', 'Support to add'], 'plain': True, 'dense': True, 'pairs': True, 'rows': [
            [f"<b>{row['Access']}<br>{row['Habits']}</b>", f"<b>{row['low']} of {row['students']}</b>", change(row['g2_change']), change(row['g3_change']),
             f"{data['support'][row['Access']]['support']}<br>{data['support'][row['Habits']]['support']}"] for _, row in most.iterrows()]}})
    return slides


# The first slide shows the project and the students in alphabetical order.
COVER = {'card': 'cover', 'title': 'Analyzing Different Portuguese Student Groups', 'subtitle': 'Data Mining I Project | Group 8', 'students': [
    'Álvaro Lozano Rebollo - 20260852', 'Henrique Reduto - 20260230', 'Stanislav Sidorovich - 20260259', 'Yassir Yigouti - 20260869']}
THANKS = {'card': 'thanks', 'title': 'Thank you!', 'subtitle': 'Group 8'}
SUBTITLES = {
    'Data preprocessing': 'Missing, duplicate and unusual values',
    'Data exploration': 'Grades, family background and access to support',
    'Feature selection': 'Inputs of the 3 perspectives',
    'Clustering analysis': 'Clusters, final grades and support'}


def build_slides(data):
    # Load both files like the notebooks, where None is a real education level.
    raw = pd.read_csv(RAW_FILE, keep_default_na=False, na_values=['']).drop(columns='Unnamed: 0')
    clean = pd.read_csv(profiles.CSV_FILE, keep_default_na=False, na_values=[''])
    parts = {'Data preprocessing': preprocessing_slides(raw), 'Data exploration': exploration_slides(clean),
             'Feature selection': selection_slides(data), 'Clustering analysis': clustering_slides(data)}

    # Each part opens with its own title card.
    for number, (part, slides) in enumerate(parts.items(), start=1):
        slides.insert(0, {'card': 'section', 'number': f'{number:02d}.', 'title': part, 'subtitle': SUBTITLES[part]})
    return {'Cover': [COVER], **parts, 'End': [THANKS]}
