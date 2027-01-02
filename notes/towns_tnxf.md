# towns_tnxf: Old village centres: Warren, Pawtuxet, Tiverton Four Corners, Lafayette
state: Rhode Island
region: ribay, riprov, risouth
date: 2027-01-02
places: 4
file: data_towns_tnxf.py

## What this batch is
The towns job (job 14), four Rhode Island village centres from the Register's historic districts. Read with
tools/form.py (record and Park Service nomination form) and one more source each: New England Today (Warren), the
Cranston historic district commission (Pawtuxet), HMdb markers (Tiverton, Lafayette). Pins looked at on the March 2026
state aerial; the Register point for Lafayette fell in woods and was moved to Ten Rod Road by the mill. Stars and brick
judged from Wikimedia Commons photographs; no pictures added. NOT checked: anything on the ground, what each building
is used for now, opening hours (the Chace-Cory House hours come from a marker photographed in 2019), whose the small
lots at Tiverton are, and any parking at Lafayette.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- source/tools/setup.sh line 28 (cp of topo/*.webp) fails with "Argument list too long" at 26,000 old maps when the
  clone sits at a long path such as /home/user/Lost-and-Hidden-Atlas. Running `ulimit -s 65536` first gets past it;
  the script itself needs fixing (find -exec, as it already does for tools).
