# CM\_Project

Building Sample ETL Pipeline \& Reporting





This project is intended to be a simple demonstration of skillset and effort for consideration of employment with the firm, Credible Mind. The data set, collected by the National Hospital Care Survey (NHCS) describes patient care in hospital-based settings, and the project aims to identify some high-level patterns contained within the data.



The usefulness of this project lies in its capacity to gauge the potential added value, and to showcase the candidate’s knowledge and aptitude. In tandem, the data is important to aid in monitoring society against rampant drug abuse and addiction.



Viewing the ingest.py file will provide a clear picture of the steps taken to pull, validate and push the data through a Python Script. Viewing the CM\_DH\_010926\\models directory, and subsequent sources.yml, stg\_CDC\_Data.yml, and stg\_CDC\_Data.sql will display the steps taken to conduct dbt validation tests on the data set.



All others can begin by engaging directly with the dashboard.



With any additional questions, please reach out to the author directly with the contact information provided.



This project was entirely developed and maintained by myself, David Helmken, using available documentation and StackOverflow for additional research. Google AI Overview was utilized in a specific instance to assist with a regex function in the front-end BI layer.





AI USAGE



Did you use AI? If yes, which tool(s)? 

Google AI Overview yielded the following query in response to a search about regular expressions to take the input string value and always return a numeric value, a hanging comma in the value set was causing an issue in the dashboard layer. 		 CAST(REGEXP\_REPLACE(VALUE, ",", "") AS NUMBER) 

&nbsp;



What did you use it for? (debugging, query optimization, dbt scaffolding, etc.) 

Mitigating the data type discrepancies in the value column of the data set, which contained both count (e.g. 37,216) and percent measures contained as strings.  

&nbsp;



What worked well / what didn’t? 

It worked smoothly. 

&nbsp;



How did you validate correctness? 

Comparing the values in the chart output against the values contained in the data set.





Time Spent

Ingestion: 1.5hr

&nbsp;     dbt: 2.5hr

&nbsp;      BI: 1hr

&nbsp;  README: 30m



The time spent exceeded the 5 hour mark as a result of documentation searching for dbt, and attempting to troubleshoot the process to achieve the desired quality checks. There was some additional time spent attempting to understand and compile the data set, which ended up being less structured than initially expected.



