Stockroom is the data pipeline that sources raw product data, transforms it into UCP-compliant records via DBT and DuckDB, and loads the results into Postgres so shops have inventory to serve. It handles everything from raw dataset downloads through normalization, shop assignment, and Pinecone indexing. 

Run once to populate, re-run to refresh.