# PDA metastasis tab (2026-11-29): a lung metastasis entry. Licence read on the PMC article page (CC BY 4.0).
# Source image: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9471/13302268/2d30ecb2196b/scr-12-01-26-0115-g006.jpg (panel B cropped).
GROUPS = []
ENTRIES = [dict(
  id='lung-metastasis', group='spread', name='Lung metastasis', species='human',
  line='Glands of PDA growing in the lung; the lung is involved in about a quarter of people with metastatic PDA.',
  images=[],
  glance=['Glands and papillae lined by tall tumour cells with large nuclei', 'A lung blood vessel full of red cells', 'Mucin and debris inside a gland'],
  remember='A gland-forming tumour in the lung may be a lung primary or a metastasis; the pathologist compares it with the pancreatic tumour.',
  features=dict(cells='Tall columnar cells with enlarged, unequal nuclei, in gland (acinar) and papillary patterns that grow along and replace the air spaces.'),
  facts=dict(where='Lung in 26% of people with metastatic PDA in MSK-MET (one cancer centre, over the whole course of disease).',
             molecular='In the case shown, the lung, liver and pancreatic tumours had the same staining profile (CK7 and MUC1 positive, CK20 and MUC2 negative).'),
  sources=['Nguyen et al. 2022, Cell 185:563–575, fig. 1 (MSK-MET)', 'Miwa et al. 2026, Surg Case Rep, doi:10.70352/scrj.cr.26-0115, figs. 6–7'])]
ADD = {'lung-metastasis': [dict(file='lung/scr-12-01-26-0115-g006.jpg', first=True, crop=(0.375, 0.08, 1, 1),
  caption='A lung metastasis of PDA: atypical glands and papillae replacing the air spaces. Scale bar 100 µm.',
  mag='H&E', credit='Miwa T et al. Surg Case Rep 2026, doi:10.70352/scrj.cr.26-0115, fig. 6B', licence='CC BY 4.0',
  page='https://pmc.ncbi.nlm.nih.gov/articles/PMC13302268/', marks=[[0.51, 0.60, 1], [0.07, 0.40, 2], [0.68, 0.22, 3]])]}
