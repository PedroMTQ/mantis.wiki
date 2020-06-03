# MANTIS

![mantis_icon](Images/mantis_icon_small.png)

**MANTIS** stands for h**M**mer A**N**no**T**ations parallel**IS**ed.  
The **main goal** of this tool is be **easy to setup** (minimal requirements and automatic download and compilation of several HMMs sources) and **easy to customize** (possibility to include additional HMMs).  
After running HMMER, hits are analyzed and processed; hit processing  ensures linking of hits with the available HMM's metadata; ensuring the results are easily integrated and interpreted by the end user (human or machine).  
This tool takes as input an aminoacids sequences fasta; if you are starting out with a genome, you can use gene prediction tools (e.g. prodigal) to "convert" it into a protein fasta.  

**Mantis is compatible with both genomes as well as metagenomes.**

- [Requirements](#requirements)
- [Quick configuration](#quick-configuration)
- [Functions](#functions)
- [Further details](#further-details)




# Straight to the point
### Requirements

- Python>=v3   
- Conda  
- HMMER>=v3

### Quick configuration
1. `git clone ssh://git@git-r3lab-server.uni.lu:8022/pedro.queiros/mantis.git`  
2. Run `conda env create -f mantis_env.yml`
3. Run `conda activate mantis_env`
4. Run `python mantis setup_databases`
5. Run `python mantis run_mantis -t target_faa`

**Custom hmms**  

        custom_hmms_folder=/path/to/mantis/hmm/custom_hmms/   
        custom_hmm=/path/to/HMM_folder/file.hmm

Custom hmms can be added in **MANTIS.config** by adding their absolute path, alternatively you may add them to the **custom_hmms** folder.
Mantis will read the folders within the custom hmms folder and use the .hmm stored in each of those folders.  



### Functions

**1. Help**  
````
python  mantis/  -h
````
**2. Setup databases**  
````
python  mantis/  setup_databases
````

**3. Check installation**  
````
python  mantis/  check_installation
````
**4. Merge HMM folder**  
````
python  mantis/  merge_hmm_folder -t target
````
**5. Annotate one sample**  
````
python mantis/ run_mantis -t target.faa -o output_folder-od organism_details -et evalue_threshold -ar acceptable_range -ov overlap_value -mc custom_MANTIS.config    
````
*example*: `python mantis run_mantis -t mantis/tests/test_sample.faa -od "Escherichia coli"`

**6. Annotate multiple samples**  
````
python mantis/ run_mantis -t target.tsv -o output_folder -et evalue_threshold -ar acceptable_range -ov overlap_value -mc custom_MANTIS.config
````
*example*: `python mantis run_mantis -t mantis/tests/test_file.tsv`

### Output files  

There are 3 output files:
 - `output_annotation.tsv`, which has all hits and their coordinates and e-values;
 - `interpreted_annotation.tsv` which has all hits, their coordinates and e-value, as well as the respective hit metadata;
- `consensus_annotation.tsv` which has all hits and their respective metadata from the best hmm sources consensus.  

The first two files can have the same query sequence in several lines (query sequence/hmm source) while the `consensus_annotation.tsv` will only have one line per query sequence (consensus/query).

# Further details

1. [Requirements](#Requirements.md)
2. [Installation](#2-installation)
3. [Configuration](#3-configuration)  
   *  [Conda environment](#31-conda-environment)
   *  [Setting your own paths](#32-setting-your-own-paths)
   *  [Custom HMMs](#33-custom-hmms)
   *  [Setting HMMs weight](#34-setting-hmms-weight)
4. [Functionalities](#4-functionalities)  
   4.1 [Setup databases](#41-setup-databases)  
   4.2 [Check installation](#42-check-installation)  
   4.3 [Merge HMM folder](#43-merge-hmm-folder)  
   4.4 [Annotating one sample](#44-annotate-one-sample)  
   4.5 [Annotating multiple samples](#45-annotate-multiple-samples)  
   4.5 [Annotating Metagenomes](#46-annotating-metagenomes)  
5. [Examples](#5-examples)  
   5.1 [Example annotate one sample](#51-example-annotate-one-sample)  
   5.2 [Example annotate multiple samples](#52-example-annotate-multiple-samples)  
6. [Output](#6-output)  
   6.1 [Mantis output](#61-mantis-output)  
   6.2 [Other outputs](#62-other-outputs)  
7. [Additional information](https://github.com/PedroMTQ/mantis/wiki/Additional-information)  
   7.1 [Reference data](#71-reference-data)  
   7.2 [What is the default e-value?](#72-what-is-the-e-value-threshold)  
   7.3 [How are hits generated?](#73-how-are-hits-generated)  
   7.4 [How are hit consensus generated?](#74-how-are-hit-consensus-generated)  
   7.5 [A note on efficiency](#75-notes-on-efficiency)  
8. [Project structure and architecture](#8-project-structure-and-architecture)  
9. [Copyright](#9-copyright)  
10. [References and acknowledgements](#10-references-and-acknowledgements)  
