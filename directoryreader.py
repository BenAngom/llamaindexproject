from llama_index.readers import SimpleDirectoryReader
from llama_index import VectorStoreIndex
import os
from dotenv import load_dotenv
import logging
import sys

load_dotenv()

def main(url: str)->None:
    # configure logging
    logging.basicConfig(stream=sys.stdout, level=logging.INFO)
    logging.getLogger().addHandler(logging.StreamHandler(stream=sys.stdout))
    
    # load documents
    documents = SimpleDirectoryReader(url).load_data()
    
    # create index
    index = VectorStoreIndex.from_documents(documents)
    
    # query engine
    query_engine =  index.as_query_engine()
    response = query_engine.query("What did the article saying please summarize it")
    print(response)
    
if __name__ == '__main__':
    main(url="/Users/benudhorangom/Documents/GenAIProject/data")

