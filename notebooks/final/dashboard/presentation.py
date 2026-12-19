"""Build the slides of the Overview page.

The slides summarise 01_data_preprocessing.ipynb and 02_data_exploration.ipynb.
Every count, mean and median is calculated from the raw and clean data with the steps of the notebooks.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import profiles

RAW_FILE = Path(__file__).resolve().parents[3] / 'data/raw/student_data.csv'
RATINGS = ['famrel', 'freetime', 'goout', 'Dalc', 'Walc', 'health']
YES_NO = ['schoolsup', 'famsup', 'paid', 'activities', 'nursery', 'higher', 'internet', 'romantic']
CATEGORIES = ['sex', 'address', 'Pstatus', 'Mjob', 'Fjob', 'reason', 'guardian']


def bar(label, value, text, note='', strong=False):
    # One bar of a chart. A strong bar is drawn in blue and the others in grey.
    return {'label': label, 'value': float(value), 'text': text, 'note': note, 'strong': strong}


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

    # Spearman correlations of the numerical features and the ordered education levels.
    numbers = clean.drop(columns='student_row_id').select_dtypes('number').copy()
    for column in ['Medu', 'Fedu']:
        numbers[column] = clean[column].map(profiles.education_levels)
    table = numbers.corr(method='spearman')
    slides.append({
        'title': 'Grades move together, and past failures go with lower grades',
        'text': [f"G2 and G3 have the strongest correlation ({table.loc['G2', 'G3']:.2f}).",
                 f"Previous failures have the strongest link with G3 outside the grades ({table.loc['failures', 'G3']:.2f}).".replace('-', '−'),
                 f"The 2 parents' education levels ({table.loc['Medu', 'Fedu']:.2f}) and the 2 alcohol ratings ({table.loc['Dalc', 'Walc']:.2f}) also rise together."],
        'source': 'Notebook 02, section 2.1. Spearman correlations, without the 2 grade change features',
        'heat': {'names': list(table), 'values': table.round(2).values.tolist()}})

    # Mean G3 by previous failures in each school.
    by_failures = clean.groupby(['school', 'failures'])['G3'].agg(['mean', 'count'])
    none = clean.loc[clean['failures'] == 0, 'G3'].mean()
    some = clean.loc[clean['failures'] > 0].groupby('failures')['G3'].mean()
    slides.append({
        'title': 'Students with previous failures have lower grades in both schools',
        'text': [f'Mean G3 is {none:.2f} with 0 failures and between {some.min():.2f} and {some.max():.2f} with 1 to 3.',
                 'Some groups are small, so the differences between 1, 2 and 3 failures are not reliable.',
                 'The group with 0 failures includes the blanks filled with 0.'],
        'source': 'Notebook 02, section 3.3',
        'panels': [{'title': f'{school}: mean G3 by previous failures', 'max': 16, 'bars': [
            bar(f'{number:.0f}', row['mean'], f"{row['mean']:.2f}", f"{row['count']:.0f} students", number == 0)
            for number, row in by_failures.loc[school].iterrows()]} for school in schools]})

    # Highest known parental education against G3 and the plan to continue studying.
    parent = numbers[['Medu', 'Fedu']].max(axis=1)
    levels = {1: 'Primary', 2: 'Middle school', 3: 'Secondary', 4: 'Higher'}
    mean_g3 = clean.groupby(parent)['G3'].mean()
    plans = clean['higher'].eq('yes').groupby(parent).mean() * 100
    sizes = parent.value_counts()
    slides.append({
        'title': 'Students with more educated parents have higher grades and more often plan to continue',
        'text': [f'From primary to higher education, mean G3 rises from {mean_g3[1]:.2f} to {mean_g3[4]:.2f}.',
                 f'The share planning higher education rises from {plans[1]:.1f}% to {plans[4]:.1f}%.',
                 f'The level is the highest known level of the 2 parents. {sizes[0]} student with no parental education and {parent.isna().sum()} with unknown levels are left out.'],
        'source': 'Notebook 02, section 4.2',
        'panels': [
            {'title': 'Mean G3 by parental education', 'max': 16, 'bars': [bar(name, mean_g3[level], f'{mean_g3[level]:.2f}', f'{sizes[level]} students', level == 4) for level, name in levels.items()]},
            {'title': 'Students planning higher education (%)', 'max': 120, 'bars': [bar(name, plans[level], f'{plans[level]:.1f}%', strong=level == 4) for level, name in levels.items()]}]})

    # Share of students with each kind of support, and G3 by school support.
    support = {'internet': 'Internet', 'famsup': 'Family support', 'schoolsup': 'School support', 'paid': 'Paid lessons'}
    reach = {name: clean[name].eq('yes').mean() * 100 for name in support}
    helped = clean.groupby('schoolsup')['G3'].agg(['mean', 'count'])
    slides.append({
        'title': 'School support reaches few students, and their grades are lower',
        'text': [f"Family support reaches {reach['famsup']:.1f}% of students, but school support only {reach['schoolsup']:.1f}%.",
                 f"Students with school support have a lower mean G3 ({helped.loc['yes', 'mean']:.2f} against {helped.loc['no', 'mean']:.2f}). This does not mean that support lowers grades, since it may go to students who already struggle."],
        'source': 'Notebook 02, section 5.1. Shares use all 649 students',
        'panels': [
            {'title': 'Students with each kind of support (%)', 'max': 100, 'bars': [bar(label, reach[name], f'{reach[name]:.1f}%', strong=name == 'schoolsup') for name, label in support.items()]},
            {'title': 'Mean G3 by school support', 'max': 16, 'bars': [bar(label, helped.loc[name, 'mean'], f"{helped.loc[name, 'mean']:.2f}", f"{helped.loc[name, 'count']:.0f} students", name == 'yes') for name, label in [('yes', 'With support'), ('no', 'Without support')]]}]})

    # Mean G3 by activities, for all students and in each school.
    activity = clean.groupby('activities')['G3'].mean()
    in_school = clean.groupby(['school', 'activities'])['G3'].agg(['mean', 'count'])
    answers = [('yes', 'In activities'), ('no', 'Not in activities')]
    slides.append({
        'title': 'The link between activities and grades depends on the school',
        'text': [f"Students in activities have a higher mean G3 overall ({activity['yes']:.2f} against {activity['no']:.2f}), but a lower one at MS.",
                 'An overall mean can hide what happens inside a school, so the 2 schools should be compared separately.'],
        'source': 'Notebook 02, section 6.2',
        'panels': [{'title': f'{school}: mean G3', 'max': 16, 'bars': [
            bar(label, in_school.loc[(school, answer), 'mean'], f"{in_school.loc[(school, answer), 'mean']:.2f}", f"{in_school.loc[(school, answer), 'count']:.0f} students", answer == 'yes')
            for answer, label in answers]} for school in schools]})

    # Findings and limitations of the last section of the notebook.
    slides.append({
        'title': 'What we learned and what limits it', 'text': [], 'source': 'Notebook 02, section 7',
        'columns': [
            {'title': 'Main findings', 'items': ['Previous failures go with lower grades in both schools.', 'They say little about how grades change between assessments.',
                                                'Students with more educated parents tend to have higher grades and more often plan to continue studying.', 'Rural students travel longer at both schools.']},
            {'title': 'Limitations', 'items': ['Blank failures and absences were read as 0, which is still to be confirmed.', 'Filled values and unknown answers can affect the comparisons.',
                                              'We do not know when the data was collected, so these links cannot establish causes.']}]})
    return slides


def build_slides():
    # Load both files like the notebooks, where None is a real education level.
    raw = pd.read_csv(RAW_FILE, keep_default_na=False, na_values=['']).drop(columns='Unnamed: 0')
    clean = pd.read_csv(profiles.CSV_FILE, keep_default_na=False, na_values=[''])
    return {'Data preprocessing': preprocessing_slides(raw), 'Data exploration': exploration_slides(clean)}
