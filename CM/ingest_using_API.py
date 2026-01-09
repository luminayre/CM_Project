
from sodapy import Socrata
import pandas as pd
#Below import is linked to the export process that only needs to be run a single time
import pandas_gbq

##Socrata Authentication and null check
client = Socrata("data.cdc.gov", None)
web_get = client.get("gypc-kpgn", limit=10000)
if not web_get:
    print("Failed to retrieve data set.")
else:

    ##Setting Pandas Options to Confirm Tabular Structure in tact for readability
    pd.set_option('display.max_rows', 1000)
    pd.set_option('display.max_columns', 1000)
    pd.set_option('display.width', 1000)

    web_df = pd.DataFrame.from_records(web_get)
    print("The number of Rows and Columns in this Dataframe, respectively, are: " + str(web_df.shape))
    print(web_df)


