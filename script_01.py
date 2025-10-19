# code to explore the target protein 'acetylcholinesterase' related to Alsheimer's disease using ChEMBL API
import pandas as pd
from chembl_webresource_client.new_client import new_client

target = new_client.target
targets = target.search("acetylcholinesterase")


df = pd.DataFrame(targets)
print("\nDataFrame of all targets:")
display(df)


# We're interested in the human acetylcholinesterase target (id: CHEMBL220)

select_target = "CHEMBL220"

# Now we retrieve all bioactivities for this target with IC50 standard type
activity = new_client.activity
res = activity.filter(target_chembl_id=select_target).filter(standard_type="IC50")

df = pd.DataFrame(res)
display(df.head(10))  # Display the first 10 entries of the bioactivities DataFrame

df.to_csv("acetylcholinesterase_bioactivities_raw.csv", index=False)
