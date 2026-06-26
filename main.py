import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# create dataframe to read csv file
df=pd.read_csv('data.csv')

# getings information about columns what are their data types
 #print(df.info())

# data cleaning
df.columns=df.columns.str.strip().str.lower().str.replace(' ','_')
df=df.drop_duplicates()

# numarical columns cleaning
print(df.columns.to_list()) # print columns list
df['price']=df['price'].astype(str).str.replace(",","").astype(float) # change data type 
df['rate_per_sqft']=df['rate_per_sqft'].astype(str).str.replace(",","").astype(int)


# categorical columns cleaning
df['status']=df['status'].str.strip().str.lower()
df['rera_approval']=df['rera_approval'].str.strip().str.lower().map({"approved by rera":True,'not approved by rera':False})
df['flat_type']=df['flat_type'].str.strip().str.lower()
df=df.drop_duplicates()

# print(df)
# print(df.info())

# QUESTIONS 
# Question 1: which is the costliest  flat in the dataset?
costliest_flat=df.loc[df['price'].idxmax()]
print(costliest_flat)


'''
let write the ouput as sentence:

price                                1226300000.0
status                              ready to move
area                                        16500
rate_per_sqft                               74323
property_type    6 BHK Apartment in DLF Camellias
locality                                Sector 42
builder_name                    Provident Capital
rera_approval                               False
bhk_count                                       6
society                             DLF Camellias
company_name                                  DLF
flat_type                               apartment
Name: 2839, dtype: object

'''
print(f"The costliest flat in the dataset is a {costliest_flat['bhk_count']} BHK apartment located in {costliest_flat['locality']}, priced at {costliest_flat['price']/10000000} crores. It is a {costliest_flat['status']} property with a rate per sqft of {costliest_flat['rate_per_sqft']}. The builder of this property is {costliest_flat['builder_name']} and it is {'approved by RERA' if costliest_flat['rera_approval'] else 'not approved by RERA'}.")


# Question 2: which locality is the hights avearge price ?
locality_avg_price = df.groupby('locality')['price'].mean().idxmax()
print(f'The locality with the highest average price is {locality_avg_price}.')

# Question 3: which locality has the highest rate per sqft ?
locality_avg_rate = df.groupby('locality')['rate_per_sqft'].mean().idxmax()
print(f'The locality with the highest average rate per sqft is {locality_avg_rate}.')


# Question 4: do ready to move properties cost more then under construction properties ?
ready_to_move_avg_price = df[df['status'] == 'ready to move']['price'].mean()
under_construction_avg_price = df[df['status'] == 'under construction']['price'].mean()

print(f"The average price of ready to move properties is {ready_to_move_avg_price/10000000} crores.")
print(f"The average price of under construction properties is {under_construction_avg_price/10000000} crores.")

if ready_to_move_avg_price > under_construction_avg_price:
    print("Ready to move properties cost more than under construction properties.")
else:
    print("Under construction properties cost more than ready to move properties.")


    # Question 5: do rera approved properties command a price permuim?
    rera_approved_avg_price = df[df['rera_approval'] == True]['price'].mean()
    rera_not_approved_avg_price = df[df['rera_approval'] == False]['price'].mean()

    print(f"The average price of RERA approved properties is {rera_approved_avg_price/10000000} crores.")
    print(f"The average price of RERA not approved properties is {rera_not_approved_avg_price/10000000} crores.")

    if rera_approved_avg_price > rera_not_approved_avg_price:
        print("RERA approved properties command a higher price.")
    else:
        print("RERA not approved properties command a higher price.")

 # Question 6: How does area impact price?
sns.scatterplot(data=df, x='area', y='price')
plt.show()

 # Question 7: which BHK configuration is most expensive?
bhk_avg_price = df.groupby('bhk_count')['price'].mean().idxmax()
print(f"The BHK configuration with the highest average price is {bhk_avg_price} BHK.")

#Question 8: Which property type is costliest?
most_expensive_propertie_type = df.groupby('property_type')['price'].mean().idxmax()
print(f"The property type with the highest average price is {most_expensive_propertie_type}.")




#Question 9:do certain builders command a higher price?
builder_avg_price = df.groupby('builder')['price'].mean().idxmax()
print(f"The builder with the highest average price is {builder_avg_price}.")

#Question 10: are larger homes more expensive per sqft?
larger_homes_avg_rate = df[df['area'] > df['area'].median()]['rate_per_sqft'].mean()
smaller_homes_avg_rate = df[df['area'] <= df['area'].median()]['rate_per_sqft'].mean()

print(f"The average rate per sqft for larger homes is {larger_homes_avg_rate}.")
print(f"The average rate per sqft for smaller homes is {smaller_homes_avg_rate}.")

if larger_homes_avg_rate > smaller_homes_avg_rate:
    print("Larger homes are more expensive per sqft.")
else:
    print("Smaller homes are more expensive per sqft.")

