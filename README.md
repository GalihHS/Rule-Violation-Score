# Knowledge Graph Experiments Setup

This project contains scripts to load knowledge graph datasets into a PostgreSQL database, run predictions, and compute evaluation metrics (dr, pr, SVR).

You can find the dr, pr, and SVR values for each rule in:
- output_family_medium_k1.txt
- output_fb15k237_k1.txt

---

## Family Medium

Create the Docker container:
docker run --name family_medium \
  -e POSTGRES_DB=family_medium \
  -e POSTGRES_USER=user \
  -e POSTGRES_PASSWORD=pwduser \
  -p 5432:5432 \
  -d postgres

Verify database:
docker exec -it family_medium psql -U user -d family_medium

Populate the database:
python kg_to_sql_family.py family_medium/train.txt 0
python kg_to_sql_family.py family_medium/preds_compgcn.txt compgcn
python kg_to_sql_family.py family_medium/preds_uniker.txt uniker
python kg_to_sql_family.py family_medium/preds_anyburl.txt anyburl

Compute results:
python compute_all_metrics_family.py family_medium/rules.txt

Output file:
output_family_medium.txt

---

## FB15K-237

Create the Docker container:
docker run --name fb15k237 \
  -e POSTGRES_DB=fb15k237 \
  -e POSTGRES_USER=user \
  -e POSTGRES_PASSWORD=pwduser \
  -p 5433:5432 \
  -d postgres

Verify database:
docker exec -it fb15k237 psql -U user -d fb15k237

Populate the database:
python kg_to_sql_fb.py fb15k-237_modified/train.txt 0
python kg_to_sql_fb.py fb15k-237_modified/preds_compgcn.txt compgcn
python kg_to_sql_fb.py fb15k-237_modified/preds_anyburl.txt anyburl
python kg_to_sql_fb.py fb15k-237_modified/preds_expressgnn.txt expressgnn

Compute results:
python compute_all_metrics_fb.py fb15k-237_modified/rules.txt

Output file:
output_fb15k237.txt

---

## Notes

- Make sure Docker is installed and running before starting.
- PostgreSQL ports:
  - Family Medium: 5432
  - FB15K-237: 5433
- Ensure dataset files are in the correct directories before running scripts.
- Prediction files and training data must already exist.

For GraphsSAGE and Rel-LLM, as an authorization is needed for the french database DV3F, we share the code of the algorithms in ./relbench and ./Rel-LLM_v4, but we do not provide the dataset.