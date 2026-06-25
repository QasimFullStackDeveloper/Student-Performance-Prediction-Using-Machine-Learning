from itertools import product

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression


GENDER_MAP = {
    'female': 'female',
    'male': 'male',
    'f': 'female',
    'm': 'male',
}

RACE_MAP = {
    'a': 'group A',
    'group a': 'group A',
    'groupa': 'group A',
    'b': 'group B',
    'group b': 'group B',
    'groupb': 'group B',
    'c': 'group C',
    'group c': 'group C',
    'groupc': 'group C',
    'd': 'group D',
    'group d': 'group D',
    'groupd': 'group D',
    'e': 'group E',
    'group e': 'group E',
    'groupe': 'group E',
}

PARENT_MAP = {
    'high school': 'high school',
    'some high school': 'some high school',
    'some college': 'some college',
    "associate's degree": "associate's degree",
    'associate': "associate's degree",
    'associates degree': "associate's degree",
    "bachelor's degree": "bachelor's degree",
    'bachelor': "bachelor's degree",
    'bachelors degree': "bachelor's degree",
    "master's degree": "master's degree",
    'master': "master's degree",
    'masters degree': "master's degree",
}

LUNCH_MAP = {
    'standard': 'standard',
    'free/reduced': 'free/reduced',
    'free reduced': 'free/reduced',
    'free-reduced': 'free/reduced',
    'free': 'free/reduced',
    'reduced': 'free/reduced',
}

PREP_MAP = {
    'none': 'none',
    'completed': 'completed',
    'complete': 'completed',
    'yes': 'completed',
    'no': 'none',
}


def load_data(path='StudentsPerformance.csv'):
    df = pd.read_csv(path)
    df['avg_score'] = df[['math score', 'reading score', 'writing score']].mean(axis=1)
    df['pass_fail'] = (df['avg_score'] >= 50).astype(int)
    X = df[['gender', 'race/ethnicity', 'parental level of education', 'lunch', 'test preparation course']]
    y = df['pass_fail']
    return df, X, y


def train_model(X, y):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    categorical_cols = X.select_dtypes(include=['object', 'category', 'str']).columns.tolist()
    numeric_cols = X.select_dtypes(include=['number']).columns.tolist()

    categorical_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='most_frequent')),
        ('onehot', OneHotEncoder(handle_unknown='ignore'))
    ])

    numeric_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='median')),
        ('scaler', StandardScaler())
    ])

    preprocessor = ColumnTransformer(
        transformers=[
            ('cat', categorical_transformer, categorical_cols),
            ('num', numeric_transformer, numeric_cols)
        ],
        remainder='drop'
    )

    model = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('model', LogisticRegression(max_iter=1000, random_state=42, class_weight='balanced'))
    ])
    model.fit(X_train, y_train)
    return model


def normalize_input(raw_value, mapper):
    key = raw_value.strip().lower()
    return mapper.get(key)


def ask_until_valid(prompt_text, mapper, hint_text):
    while True:
        raw = input(prompt_text)
        normalized = normalize_input(raw, mapper)
        if normalized is not None:
            return normalized
        print(f'Invalid input. {hint_text}')


def save_labeled_preview(df, out_path='deliverables/model_use/StudentsPerformance_with_labels.csv'):
    export_df = df.copy()
    export_df.to_csv(out_path, index=False)
    return out_path


def show_fail_like_examples(model, X):
    values = {
        'gender': sorted(X['gender'].dropna().unique().tolist()),
        'race/ethnicity': sorted(X['race/ethnicity'].dropna().unique().tolist()),
        'parental level of education': sorted(X['parental level of education'].dropna().unique().tolist()),
        'lunch': sorted(X['lunch'].dropna().unique().tolist()),
        'test preparation course': sorted(X['test preparation course'].dropna().unique().tolist()),
    }

    rows = []
    for combo in product(
        values['gender'],
        values['race/ethnicity'],
        values['parental level of education'],
        values['lunch'],
        values['test preparation course'],
    ):
        rows.append({
            'gender': combo[0],
            'race/ethnicity': combo[1],
            'parental level of education': combo[2],
            'lunch': combo[3],
            'test preparation course': combo[4],
        })

    grid = pd.DataFrame(rows)
    probs = model.predict_proba(grid)[:, 1]
    grid['pass_probability'] = probs
    grid = grid.sort_values('pass_probability', ascending=True).reset_index(drop=True)

    print('\nLowest PASS-probability profiles (use these to test FAIL cases):')
    for i in range(min(5, len(grid))):
        r = grid.iloc[i]
        print(
            f"{i+1}) gender={r['gender']}, race={r['race/ethnicity']}, parent_edu={r['parental level of education']}, "
            f"lunch={r['lunch']}, prep={r['test preparation course']} -> PASS prob={r['pass_probability']:.3f}"
        )


def explain_model_logic():
    print('\nHow this model works (simple):')
    print('- It does NOT take student marks as input in this demo script.')
    print('- It predicts pass/fail only from background features: gender, race group, parent education, lunch, test prep.')
    print('- Marks were used only to create the training label (pass_fail) in historical data.')
    print('- This is why it may still predict PASS often if dataset has many PASS records.')


def ask_user_and_predict(model):
    print('\nEnter student details. Short forms are accepted.')
    print("Example: race can be 'A' or 'group A'.")
    print('Note: race/ethnicity groups are dataset category labels, not biological races.\n')

    gender = ask_until_valid(
        'gender [female/male or f/m]: ',
        GENDER_MAP,
        'Use female/male or f/m.'
    )
    race = ask_until_valid(
        'race/ethnicity [A/B/C/D/E or group A..E]: ',
        RACE_MAP,
        'Use A/B/C/D/E (or group A/group B/.../group E).'
    )
    parent = ask_until_valid(
        "parental education [high school/some high school/some college/associate\'s degree/bachelor\'s degree/master\'s degree]: ",
        PARENT_MAP,
        'Use one of the shown education levels.'
    )
    lunch = ask_until_valid(
        'lunch [standard/free/reduced]: ',
        LUNCH_MAP,
        'Use standard or free/reduced (free and reduced both map to free/reduced).'
    )
    prep = ask_until_valid(
        'test preparation [none/completed]: ',
        PREP_MAP,
        'Use none/completed.'
    )

    sample = pd.DataFrame([{
        'gender': gender,
        'race/ethnicity': race,
        'parental level of education': parent,
        'lunch': lunch,
        'test preparation course': prep
    }])

    prob_pass = float(model.predict_proba(sample)[0][1])
    pred = 1 if prob_pass >= 0.5 else 0
    label = 'PASS' if pred == 1 else 'FAIL'

    print('\nPrediction:', label)
    print(f'Probability of PASS: {prob_pass:.3f}')


def score_rule_demo():
    print('\nOptional direct rule check (uses marks):')
    print('If you already know marks, this deterministic rule is used in training labels: avg >= 50 => PASS.')


if __name__ == '__main__':
    df, X, y = load_data('StudentsPerformance.csv')
    model = train_model(X, y)
    saved_path = save_labeled_preview(df)
    print(f'Labeled CSV saved at: {saved_path}')
    explain_model_logic()
    show_fail_like_examples(model, X)
    score_rule_demo()
    ask_user_and_predict(model)
