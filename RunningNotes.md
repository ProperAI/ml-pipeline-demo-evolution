# Project Notes
Potential Circlebacks or Unresolved:
- May need to add dependencies piecemeal as I figure out along the way
- add to config as needed
- add to / adjust utils/common.py
- update/edit src/configuration
- add code in data validation module to detect data drift
-  ' ' ' for schema validation?

Note capabilites of newest version of MLFlow, which i have installed 2.20.1
* not 100% sure of the Capstone25/src/Captstone25 structure. Already I see differnece between demo8 and mine...




Decision points:
- using pip instead of anaconda to a) capture all dependencies, and b) transfer more easily to aws
- actually using conda... will see how it translates with pip in aws
  -- am using pip install sometimes, as necessary

Note use of logaru as a trial; which to go with...

Where should data live? Do I need to include uri plus zip utilities or can it just live local?
- how do these change as the model lives in different places

Libraries added:
- python-dotenv:  for use with pulling from .env file
- - will pull from .env file within Capstone25, without needing to call it out in code; see data_ingestion.ipynb
- loguru: light and easy logging utility

Future model/process evolutions:
- make automated the dropping/inclusion of raw data based on on number of unique values, etc.
- change datatype of data to reduce footprint; examine impact on time/space










