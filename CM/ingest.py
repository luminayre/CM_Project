import pandas as pd
import pandas_gbq

##Confirming Working Directory to Ensure CSV File is Correctly Placed
##print(os.getcwd())


##Setting Pandas Options to Confirm Tabular Structure in tact for readability
pd.set_option('display.max_rows', 1000)
pd.set_option('display.max_columns', 1000)
pd.set_option('display.width', 1000)

##Reading the file from the local project repository
df = pd.read_csv('Drug_Use_Data_from_Selected_Hospitals_20260108.csv')

###VALIDATIONS
##Null Validation
if df.empty:
    print("Data set is unexpectedly empty.")

##Confirming Row & Column Count
##Expected Rows: 8,068
##Expected Columns: 10
print("The number of Rows and Columns in this dataset, respectively, are: " + str(df.shape))
df_columns = df.columns


##Identifying Expected Column/Schema List
expected_columns = ['FIGURE', 'SETTING', 'INDICATOR', 'GROUP', 'SUBGROUP', 'TIME', 'START_TIME', 'END_TIME', 'VALUE', 'MEASURE']

#Additional confirmation of Column Size
list_df = []
for i in df_columns:
    list_df.append(i)

##Additional Column Validation
assert set(expected_columns) == set(df_columns), "Schema Mismatch"


##Validation Outputs
print("Column Match Confirmed")

print("There are " + str(len(df_columns)) + " columns, and their headers are: " + ", ".join(list_df))

print(df)


##Exporting DataFrame to BigQuery, Commented out after running once to avoid accidental overwrites or errors

# pandas_gbq.to_gbq(df, 'CDC_Data.candidate_DavidHelmken_mental_health', project_id='credible-mind-483720')

#dbt-923@credible-mind-483720.iam.gserviceaccount.com