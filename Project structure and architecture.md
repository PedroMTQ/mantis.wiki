# Project Structure and architecture
This should be of no concern to the end user but this project is divided into several folders and `.py` files:  

- `Images` contains images used in this repository
- `References` contains references folders and related metadata. It also contains the `custom_refs` folder
  * `custom_refs` is an empty folder where the user can store their own reference profiles (1 folder per data source, custom hmm should be merged together and pressed with `hmmpress`)
- `tests` contains sample files when running `run_test`
- `source` contains the all of MANTIS' code
    * `cython_src` contains the Cython code responsible for compiling the hit extraction algorithm. Cython was used to increase efficiency.
    * `__main__.py` is the front of the program, this is how the user can interact with the MANTIS by simply calling on the MANTIS folder  
    * `MANTIS.config` is where the user can setup their custom paths, according to their own environment 
    * `MANTIS.py` contains main front for launching the annotations, it inherits from all other classes
    * `Multiprocessing.py` contains all the code responsible for multiprocessing
    * `Assembler.py`  has all the methods for setting up paths.
    * `Database_generator.py`  has all the methods for setting up the databases.
    * `Metadata.py` handles the interpretation of the generated annotations. Most references need to be linked to their respective metadata in order to extract usable information.
    * `Metadata_SQLITE_Connector.py` handles the generation of SQL databases for the metadata.tsv files.
    * `Taxonomy_SQLITE_Connector.py` handles the generation of SQL databases for the lineage retrieval of NCBI and GTDB taxonomies.
    * `Processor.py` handles the processing of HMMER's or Diamond's output. It contains the algorithms for finding the best query hits.
    * `Consensus.py` handles the generation of query sequences consensus. It inherits from `UniFunc_wrapper.py`. It contains the algorithms for finding the best query hits.
    * `UniFunc_wrapper.py` wrapper for UniFunc, a text mining tool to measure functional descriptions similarity.
    * `Exceptions.py` contains several custom exceptions
    * `utils.py`  contains small functions that are universal to Mantis  

Several folders are also created when setting up this annotator, they are quite self-explanatory. Please don't move them.