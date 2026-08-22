Python 3.12.9 (tags/v3.12.9:fdb8142, Feb  4 2025, 15:27:58) [MSC v.1942 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
# ==============================================================================
# PROJECT: Automated In Silico Primer Design Pipeline
# TARGET GENE: Human TP53 (Cellular Tumor Antigen p53)
# ==============================================================================


# Load the primer3 library into our script
import primer3
# Define a real fragment of the human TP53 gene to act as our PCR template
tp53_sequence = "ATGGAGGAGCCGCAGTCAGATCCTAGCGTCGAGCCCCCTCTGAGTCAGGAAACATTTTCAGACCTATGGAAACTACTTCCTGAAAACAACGTTCTGTCCCCCTTGCCGTCCCAAGCAATGGATGATTTGATGCTGTCCCCGGACGATATTGAACAATGGTTCACTGAAGACCCAGGTCCAGATGAAGCTCCCAGAATGCCAGAGGCTGCTCCCCGCGTGGCCCCTGCACCAGCAGCTCCTACAC"
# Create a dictionary to hold our target sequence and its ID for the library
>>> seq_args = {'SEQUENCE_ID': 'TP53_Target', 'SEQUENCE_TEMPLATE': tp53_sequence}
>>> 
>>> # Set the rules for our PCR primers (optimal size 20 bases, min 18, max 25)
>>> primer_settings = {'PRIMER_OPT_SIZE': 20, 'PRIMER_MIN_SIZE': 18, 'PRIMER_MAX_SIZE': 25}
>>> 
>>> # Add melting temperature limits: optimal 60 C, minimum 57 C, maximum 63 C
>>> primer_settings.update({'PRIMER_OPT_TM': 60.0, 'PRIMER_MIN_TM': 57.0, 'PRIMER_MAX_TM': 63.0})
>>> 
>>> # Add GC content limits to ensure primer stability (between 40% and 60%)
>>> primer_settings.update({'PRIMER_MIN_GC': 40.0, 'PRIMER_MAX_GC': 60.0})
>>> 
>>> # Run the algorithm to generate the best primer pairs based on our settings
>>> primer_results = primer3.bindings.design_primers(seq_args, primer_settings)
>>> 
>>> # Format and print a final summary report of the best primer pair
>>> print(f"""
... === TP53 Primer Design Report ===
... Product Size:   {primer_results['PRIMER_PAIR_0_PRODUCT_SIZE']} bp
... 
... Forward Primer: {primer_results['PRIMER_LEFT_0_SEQUENCE']}
... Forward Tm:     {primer_results['PRIMER_LEFT_0_TM']:.2f} C
... 
... Reverse Primer: {primer_results['PRIMER_RIGHT_0_SEQUENCE']}
... Reverse Tm:     {primer_results['PRIMER_RIGHT_0_TM']:.2f} C
... =================================
... """)

=== TP53 Primer Design Report ===
Product Size:   117 bp

Forward Primer: ACAACGTTCTGTCCCCCTTG
Forward Tm:     60.18 C

Reverse Primer: CTGGCATTCTGGGAGCTTCA
Reverse Tm:     60.03 C
=================================

