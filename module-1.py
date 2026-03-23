import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Dataset
salary_by_college = pd.read_csv('salaries-by-college-type.csv')

salary_by_college['Starting Median Salary'] = salary_by_college['Starting Median Salary'].replace(r'[\$,]', '', regex=True).astype(float)
salary_by_college['Mid-Career Median Salary'] = salary_by_college['Mid-Career Median Salary'].replace(r'[\$,]', '', regex=True).astype(float)

# Cleaning
top_unis_names = [
    "Princeton University",
    "Harvard University",
    "Dartmouth College",
    "Yale University",
    "University of Pennsylvania",
    "Cornell University",
    'Brown University',
    'Columbia University',
   'University of California, Berkeley',
    'University of Virginia (UVA)',
    'University of California at Los Angeles (UCLA)',
    'University of California, San Diego (UCSD)',
    'University of California, Davis',
    'University of Colorado - Boulder (UCB)',
    'University of California, Irvine (UCI)',
    'University of Illinois at Urbana-Champaign (UIUC)',
    'Texas A&M University',
    'Binghamton University',
    'University of Maryland, College Park',
    'University of California, Santa Barbara (UCSB)',
    'University of Texas (UT) - Austin',
    'University of Michigan',
    'Stony Brook University',
    'Rutgers University',
    'Purdue University',
    'University of Connecticut (UConn)',
    'University of Massachusetts (UMass) - Amherst',
    'University of Florida (UF)',
    'University of Wisconsin (UW) - Madison',
    'Louisiana State University (LSU)',
    'George Mason University',
    'University of Arizona',
    'Clemson University',
    'University of Georgia (UGA)',
    'Pennsylvania State University (PSU)',
    'University of Washington (UW)',
    'Michigan State University (MSU)',
    'San Diego State University (SDSU)',
    'Auburn University',
    'Washington State University (WSU)',
    'Iowa State University',
    'University of Delaware',
    'University of Minnesota',
    'Arizona State University (ASU)',
    'University of California, Santa Cruz (UCSC)',
    'Indiana University (IU), Bloomington',
    'University of Iowa (UI)',
    'Ohio State University (OSU)',
    'North Carolina State University (NCSU)',
    'Oregon State University (OSU)',
    'University of Utah',
    'University of Oklahoma',
    'University of Arkansas',
    'University of Vermont (UVM)',
    'University of Illinois at Chicago',
    'University of Kansas',
    'University of North Carolina at Chapel Hill (UNCH)',
    'University of Alabama, Tuscaloosa',
    'University of California, Riverside (UCR)',
    'University of Missouri - Columbia',
    'University of Nebraska',
    'Oklahoma State University',
    'University of Mississippi',
    'Colorado State University (CSU)',
    'University of Oregon',
    'University of Kentucky (UK)',
    'University of New Hampshire (UNH)',
    'University of Maryland Baltimore County (UMBC)',
    'University of Tennessee',
    'University of North Carolina at Charlotte (UNCC)',
    'Florida State University (FSU)',
    'University of Central Florida (UCF)',
    'University of South Carolina',
    'University of South Florida (USF)',
    'University of Alabama at Birmingham (UAB)',
    'Ohio University'
]

schools = salary_by_college[salary_by_college["School Name"].isin(top_unis_names)].copy()


sbd = salary_by_college[(salary_by_college['School Type'] == 'State') & 
                                (~salary_by_college['School Name'].isin(top_unis_names))]
[['School Name', 'School Type', 'Starting Median Salary', 'Mid-Career Median Salary']]

sbd['Starting Median Salary'] = sbd ['Starting Median Salary'].replace(r'[\$,]', '', regex=True).astype(float)
sbd['Mid-Career Median Salary'] =  sbd ['Mid-Career Median Salary'].replace(r'[\$,]', '', regex=True).astype(float)


# # Visualizations

# # Box Plots (Side by Side)

top_uni_means = [schools['Starting Median Salary'].mean(), schools['Mid-Career Median Salary'].mean()]
sbd_means = [salary_by_college['Starting Median Salary'].mean(), salary_by_college['Mid-Career Median Salary'].mean()]


w, x = 0.35, np.arange(2)
fig, ax = plt.subplots(figsize=(10, 7))

ax.bar(x - w/2, top_uni_means, width=w, label="Top Universites")
ax.bar(x + w/2, sbd_means, width = w, label = "State Schools")


ax.set_xticks(x)
ax.set_xticklabels(['Starting Salary', 'Mid-career Salary'])
ax.set_ylabel("Median Salary")
ax.legend()
ax.set_title('Earnings from Top Universities vs State Schools')
plt.tight_layout()
plt.show()

# Box plot

fig, ax = plt.subplots(figsize=(10,7))

data = [schools['Starting Median Salary'], schools['Mid-Career Median Salary'],
        sbd['Starting Median Salary'], sbd['Mid-Career Median Salary']]
plot_labels = ["Top - Entry", "Top - Mid-Career", "State - Entry", "State - Mid-Career"]

box_plot = ax.boxplot(data, labels=plot_labels)
plt.title("Top Universities vs State Schools Earnings")
plt.show()