# Output

## Mantis Output

This tool generates 3 tab-separated output files (along with HMMER's default output), the `output_annotation.tsv`,`integrated_annotation.tsv`, and `consensus_annotation.tsv`.
Keep in mind Mantis only outputs sequences for which at least one homolog was found.

The `output_annotation.tsv` will look something like this:

| Query  | Ref_file | Ref_hit |  Ref_hit_accession |  evalue |  bitscore | Direction | Query_length | Query_hit_start | Query_hit_end | Ref_hit_start | Ref_hit_end | Ref_length |
| :-------------: | :-------------: | :-------------: | :-------------: | :-------------: | :-------------: | :-------------: | :-------------: | :-------------: | :-------------: | :-------------: | :-------------: | :-------------: |
| Query_1  | ref_file_1  | ref_hit_1  | ref_hit_1_accession  | 2.1e-46  | 5520  | Forward/Reverse  | 154  | 64  | 90  | 85  | 105  | 180  |

The `output_annotation.tsv` is not very informative when we need to connect our annotations to metadata, that's why I've included `integrated_annotation.tsv`.


The `integrated_annotation.tsv` will look something like this:  


| Query  | Ref_file | Ref_hit |  Ref_hit_accession |  evalue |  bitscore | Direction | Query_length | Query_hit_start | Query_hit_end | Ref_hit_start | Ref_hit_end | Ref_length | I | Links |  |  |
| :-------------: | :-------------: | :-------------: | :-------------: | :-------------: | :-------------: | :-------------: | :-------------: | :-------------: | :-------------: | :-------------: | :-------------: | :-------------: | :-------------: | :-------------: | :-------------: |:-------------: |
| Query_1  | ref_file_1  | ref_hit_1  | ref_hit_1_accession  | 2.1e-46  | 5520  | Forward  | 154  | 64  | 90  | 85  | 105  | 180  | I|  pfam:link_1  | enzyme_EC:link_2  | description:free_text  |
| Query_1  | ref_file_1  | ref_hit_2  | ref_hit_2_accession  | 1e-43  | 3500  | Reverse  | 154  | 95  | 130  | 3  | 41  | 70  | I|  ko:link_3  | enzyme_EC:link_4 | description:free_text  |
| Query_1  | ref_file_2  | ref_hit_2  | ref_hit_2_accession  | 1e-43  | 3500  | Reverse  | 154  | 51  | 95  | 1  | 56  | 70  | I|  ko:link_5  | enzyme_EC:link_6 | description:free_text  |



See [Intra-reference hit processing](https://github.com/PedroMTQ/mantis/wiki/Additional-information#intra-reference-hit-processing) to understand how Mantis is capable of capturing multiple matches for the same protein sequence within the same reference dataset.
However, some query sequences may have different hits against our HMM sources, it is therefore necessary to find some sort of consensus between the several hits:

The `consensus_annotation.tsv` will look something like this:  

| Query  | Ref_Files | Ref_Hits | Consensus_hits | Total_hits | I | Links |  |  |
| :-------------: | :-------------: | :-------------:| :-------------:| :-------------: | :-------------: | :------------- | :------------- | :------------- |
| Query_1  | ref_file_1;ref_file_2  | ref_hit_1;ref_hit_2  | 3 | 3 | I|  pfam:link_1  | enzyme_EC:link_2  | description:free_text  |
| Query_2  | ref_file_3;  | ref_hit_3  | 4 | 5 | I | ko:link_1  | description:free_text  |  |

The consensus coverage is the amount of hit sources that reached a consensus out of all the hit sources for the current query sequence (if there are 4 hits in the consensus and we had a total of 5 hits, then the consensus coverage is 4/5). If the consensus coverage is quite low, consider also taking a look at the results in the integrated_annotation.tsv.    
Note how each line now corresponds to a query sequence and how this query sequence can match against different HMM sources, thus having different HMM profile matches.  
The consensus is not a mere agglomerate of all the matches found across the different HMM sources, it is actually a group of hits that form a consensus. Please see [Inter-reference hit processing](https://github.com/PedroMTQ/mantis/wiki/Additional-information#inter-reference-hit-processing) for more information.


## Other outputs

### KEGG module completeness
Mantis can also generate a KEGG modules completeness matrix (add `-km` when running Mantis):

| Module  | Sample1 | Sample2 | 
| :-------------: | :-------------: | :-------------:|
| M01  | 0.5 | 0.3 | 
| M02  | 0.2 | 0.01 | 
| ...  | ...| ... | 
| M0N  | 0.6 | 0.8 | 

In verbose mode (i.e. `--verbose_kegg_matrix / -vkm`) additional information is provided:

| Module  | Sample1 | KOs Sample1 | Missing KOs Sample1 |  Sample2 | KOs Sample2 | Missing KOs Sample2 | 
| :-------------: | :-------------: |:-------------: | :-------------:|:-------------: | :-------------:|:-------------:|
| M01 module_description | 0.5 | KO1,...KON | KO1,...KON | 0.5 | KO1,...KON | KO1,...KON | 
| M02 module_description | 0.2 | KO1,...KON | KO1,...KON | 0.2 | KO1,...KON |  KO1,...KON | 
| ...  | ...| ... | ...| ... | ... | ... | 
| M0N module_description | 0.6 | KO1,...KON | KO1,...KON |0.6 | KO1,...KON |  KO1,...KON | 

### Uploading results to KEGG mapper

If you would like to upload these results to KEGG mapper you can simply use the code below:
```
def get_sample_kos(annotation_file):
    res = set()
    sample_name = annotation_file.split(SPLITTER)[-2]
    with open(annotation_file) as file:
        line = file.readline()
        while line:
            line = line.strip('\n')
            line = line.split('\t')
            kegg_kos = [i.replace('kegg_ko:', '') for i in line if 'kegg_ko:' in i]
            res.update(kegg_kos)
            line = file.readline()
    print(sample)
    print(res)
```

This will give you a set of all the KOs within your sample, which you can then upload to KEGG mapper.


### Intermediate files

Mantis also generates other output files and folders, these can be viewed to keep track of job's execution or HMMER's output files.
 - searchout: contains the domtblout files generated by HMMER and Diamond
 - output_hmmer: contains HMMER's console output
 - Mantis.out: contains Mantis's console output

Intermediate files are removed by default, `-k` to keep them.