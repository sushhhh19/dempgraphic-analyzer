import pandas as pd
def calculate_demographic_data(print_data=True):
    # load the data
    df = pd.read_csv('adult.data.csv')
    # 1. count of each race
    race_count = df['race'].value_counts()
    # 2. average age of men
    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)
    # 3. percentage of people who have a Bachelor's degree
    percentage_bachelors = round(
        (df['education'] == 'Bachelors').sum() / len(df) * 100, 1
    )
    # 4 & 5. Advanced education
    advanced_edu = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    higher_education_rich = round(
        (df[advanced_edu & (df['salary'] == '>50K')].shape[0]) / 
        (df[advanced_edu].shape[0]) * 100, 1
    )
    lower_education_rich = round(
        (df[advanced_edu & (df['salary'] == '>50K')].shape[0]) /
        df[advanced_edu].shape[0] * 100, 1
    )
    # 6. minimum hours worked per week
    min_work_hours = df['hours-per-week'].min()
    # 7. percentage of minimum hour workers earning >50K
    min_workers = df[df['hours-per-week'] == min_work_hours]
    rich_percentage = round(
        (min_workers[min_workers['salary'] == '>50K'].shape[0]) / 
        min_workers.shape[0] * 100, 1
    )
    # 8. country with highest percentage of people earning >50K
    country_rich = (
        df[df['salary'] == '>50K']['native-country'].value_counts() /
        df['native-country'].value_counts() * 100
    )
    highest_earning_country = country_rich.idxmax()
    highest_earning_country_percentage = round(country_rich.max(), 1)
    # 9. most popular occupation for >50K in India
    top_IN_occupation = (
        df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
        ['occupation'].value_counts().idxmax()
    )
    # print the results
    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelor's degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupation in India:", top_IN_occupation)
    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }