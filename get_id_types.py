def get_ids_metadata(ref_file_path):
    print(ref_file_path)
    res=set()

    with open(ref_file_path, 'r') as file:
        line = file.readline()
        while line:
            line = line.strip('\n')
            line = line.split('\t')
            current_ref = line[0]
            annotations = line[2:]
            for link in annotations:
                if link:
                    temp_link = link.split(':')
                    link_type = temp_link[0]
                    if link_type == 'kegg_cazy': link_type = 'cazy'
                    if link_type == 'kegg_ec': link_type = 'enzyme_ec'
                    res.add(link_type)
            line = file.readline()
    res= sorted(res)
    res= [f'`{i}`' for i in res]
    res= ', '.join(res)
    print(res)
    return res

get_ids_metadata('/media/HDD/data/mantis_references/kofam/metadata.tsv')
get_ids_metadata('/media/HDD/data/mantis_references/bigg_genes/metadata.tsv')
get_ids_metadata('/media/HDD/data/mantis_references/bigg_reactions/metadata.tsv')
get_ids_metadata('/media/HDD/data/mantis_references/NCBI/NCBIG/metadata.tsv')
get_ids_metadata('/media/HDD/data/mantis_references/NOG/NOGG/NOGG_sql_annotations.tsv')
get_ids_metadata('/media/HDD/data/mantis_references/pfam/metadata.tsv')
get_ids_metadata('/media/HDD/data/mantis_references/tcdb/metadata.tsv')
get_ids_metadata('/media/HDD/data/mantis_references/uniprot_ec/metadata.tsv')
get_ids_metadata('/media/HDD/data/mantis_references/uniprot_rhea/metadata.tsv')
get_ids_metadata('/media/HDD/data/mantis_references/uniprot_reactome/metadata.tsv')