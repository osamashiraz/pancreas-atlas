# Open H&E for liver and peritoneal metastasis and for neuroendocrine carcinoma (2026-11-30).
# Every licence was read in the article's licence statement (PMC / Europe PMC full text): all CC BY 4.0.
# The peritoneal panels are about 235 px wide in the source, so they were cropped and enlarged 2x (Lanczos) before adding;
# see manifest-spread2.json for crops, hashes and the enlargement.
GROUPS = []
ENTRIES = [dict(
  id='peritoneal-metastasis', group='spread', name='Peritoneal metastasis', species='human',
  line='Glands of PDA growing in the peritoneum, the lining of the abdominal cavity, in dense fibrous stroma.',
  images=[],
  glance=['An angular malignant gland lined by atypical cells', 'Pale secretion and debris in the gland', 'Dense pink fibrous stroma around the glands'],
  remember='The deposit looks like the primary tumour: the same irregular glands in the same dense stroma.',
  features=dict(architecture='Irregular, angular glands infiltrating fibrous tissue of the peritoneum, each surrounded by desmoplastic stroma.'),
  facts=dict(where='MSK-MET groups the peritoneum with other intra-abdominal sites: 42% of people with metastatic PDA (one cancer centre, over the whole course of disease).',
             outlook='Poor: median survival 7–8 months with combination chemotherapy, in selected patients.'),
  sources=['Nguyen et al. 2022, Cell 185:563–575, fig. 1 (MSK-MET)', 'Detlefsen et al. 2024, Pleura Peritoneum, doi:10.1515/pp-2024-0001, introduction and fig. 4'])]

MIWA = dict(credit='Miwa T et al. Surg Case Rep 2026, doi:10.70352/scrj.cr.26-0115, fig. 4B', licence='CC BY 4.0', page='https://pmc.ncbi.nlm.nih.gov/articles/PMC13302268/')
ZARK = dict(credit='Al Zarkali O et al. Cureus 2025, doi:10.7759/cureus.79923, fig. 2C', licence='CC BY 4.0', page='https://pmc.ncbi.nlm.nih.gov/articles/PMC11961017/')
DETL = dict(licence='CC BY 4.0', page='https://pmc.ncbi.nlm.nih.gov/articles/PMC11211652/')
TOHM = dict(credit='Tohmatsu Y et al. Surg Case Rep 2025, doi:10.70352/scrj.cr.24-0064, fig. 5D', licence='CC BY 4.0', page='https://pmc.ncbi.nlm.nih.gov/articles/PMC11933743/')

ADD = {
 'liver-metastasis': [
  dict(file='PMC13302268_F4.jpg', first=True, crop=(0.345, 0.09, 1, 1), mag='H&E', marks=[[0.45, 0.45, 2], [0.12, 0.55, 3]],
       caption='A resected liver metastasis of PDA: irregular, fused glands with mucin, infiltrating fibrous stroma. Scale bar 100 µm.', **MIWA),
  dict(file='PMC11961017_FIG2.jpg', crop=(0.258, 0.585, 0.745, 1), mag='H&E, frozen section, 20x', marks=[[0.5, 0.55, 2]],
       caption='Liver biopsy taken during surgery: malignant glands with large, crowded nuclei, consistent with metastatic pancreatic adenocarcinoma.', **ZARK)],
 'peritoneal-metastasis': [
  dict(file='PMC11211652_Fig4_PMPC_B_x2.png', first=True, mag='H&E, high power', marks=[[0.6, 0.58, 1], [0.44, 0.7, 2], [0.1, 0.12, 3]],
       caption='Peritoneal metastasis of PDA before treatment: an angular malignant gland in dense fibrous stroma. Enlarged from a small source panel.',
       credit='Detlefsen S et al. Pleura Peritoneum 2024, doi:10.1515/pp-2024-0001, fig. 4B (PM-PC)', **DETL),
  dict(file='PMC11211652_Fig4_PMPC_A_x2.png', mag='H&E, low power', marks=[[0.3, 0.55, 1], [0.55, 0.45, 3]],
       caption='The same biopsy at low power: infiltrating glands in the fibrous tissue of the peritoneum. Enlarged from a small source panel.',
       credit='Detlefsen S et al. Pleura Peritoneum 2024, doi:10.1515/pp-2024-0001, fig. 4A (PM-PC)', **DETL)],
 'pannec': [
  dict(file='PMC11933743_fig5.jpg', first=True, crop=(0.648, 0, 0.995, 0.88), mag='H&E, 400x', marks=[[0.3, 0.35, 1], [0.62, 0.62, 3]],
       caption='Large-cell neuroendocrine carcinoma, resected after chemotherapy: solid sheets of large, round to polygonal cells with mitoses. Necrosis was slight in this specimen.', **TOHM)],
}
