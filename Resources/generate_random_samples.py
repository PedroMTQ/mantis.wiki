from random import choice
from random import randint

def yield_sequence(sample_file):
    with open(sample_file) as file:
        line=file.readline()
        seq = ''
        while line:
            if line[0]=='>':
                if seq: yield seq
                seq = ''
            elif line[0]!='>':
                line=line.strip('\n')
                seq+=line
            line=file.readline()
        if not line: yield seq

def generate_random_seqs(sample_file,number_seqs):
    '''
    while not in desired amount of seqs:
    readfile
    choice to add seq or skip
    choice - how many to edit (1-10)
    choice to add letter or remove
    if choice to add letter:  choice letter
    choose positions (how many to edit)
    '''
    c=0
    seqs_gen = yield_sequence(sample_file)
    aa_letters=['A','R','N','D','B','C','E','Q','Z',
                'G','H','I','L','K','M','F','P','S',
                'T','W','Y','V']
    while c<number_seqs:
        try:
            current_seq=next(seqs_gen)
        except:
            seqs_gen = yield_sequence(sample_file)
            current_seq=next(seqs_gen)
        skip=choice([False,True])
        if not skip:
            current_seq=list(current_seq)
            to_edit=randint(0,len(current_seq)//10)
            for e in range(to_edit):
                pos_to_edit=randint(0,len(current_seq)-1)
                add_or_remove=choice(['add','remove'])
                if add_or_remove=='add':
                    letter=choice(aa_letters)
                    current_seq.insert(pos_to_edit,letter)
                else:
                    current_seq.pop(pos_to_edit)
            current_seq=''.join(current_seq)
            yield current_seq
            c+=1

def create_random_sample(sample_file,
                         output_file,
                         number_seqs):
    if number_seqs:
        random_seqs_gen=generate_random_seqs(sample_file,
                                             number_seqs)
        c=1
        with open(output_file,'w+') as file:
            for seq in random_seqs_gen:
                if c>1:
                    line='\n>random_seq_'+str(c)+'\n'+seq
                else:
                    line='>random_seq_'+str(c)+'\n'+seq
                file.write(line)
                c+=1

if __name__=='__main__':
    sample_file='uniprot_proteins.faa'
    for n in [10,100,1000,5000,10000,50000,100000]:
        output_file=str(n)+'_seqs.faa'
        create_random_sample(sample_file,output_file,n)
