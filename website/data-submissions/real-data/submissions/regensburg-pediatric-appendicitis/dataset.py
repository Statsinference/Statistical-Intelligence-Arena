"""Build the documented source release from its public publisher file."""

from io import BytesIO

import pandas as pd

from real_data.schema import DatasetDefinition, Download, Field, TableSpec

FIELDS = (
    Field('Age', 'number', 'Age at hospital admission, from date of birth.', nullable=True, missing_values=('',), unit='years'),
    Field('BMI', 'number', 'Weight divided by squared height, recorded at admission.', nullable=True, missing_values=('',), unit='kg/m²'),
    Field('Sex', 'string', 'Sex recorded at admission.', nullable=True, missing_values=('',), codes={'female': 'female', 'male': 'male'}),
    Field('Height', 'number', 'Height recorded at admission.', nullable=True, missing_values=('',), unit='cm'),
    Field('Weight', 'number', 'Weight recorded at admission.', nullable=True, missing_values=('',), unit='kg'),
    Field('Length_of_Stay', 'integer', 'Hospital stay duration recorded at discharge.', nullable=True, missing_values=('',), unit='days'),
    Field('Management', 'string', 'Management assigned by a senior pediatric surgeon. The workbook distinguishes conservative management, primary surgery, and surgery after a prior admission. The release also contains one simultaneous appendectomy entry.', nullable=True, missing_values=('',)),
    Field('Severity', 'string', "Source severity grouping based on appendicitis findings. The source's uncomplicated group includes patients without appendicitis.", nullable=True, missing_values=('',), codes={'uncomplicated': 'uncomplicated or no appendicitis', 'complicated': 'complicated appendicitis'}),
    Field('Diagnosis_Presumptive', 'string', 'Suspected diagnosis documented after the initial clinical evaluation or a period of observation. Free-text entries are retained.', nullable=True, missing_values=('',)),
    Field('Diagnosis', 'string', 'Source appendicitis label. Histology informs the surgical cases. In conservative cases, the documented rule uses a score of at least 4 on either AS or PAS and an appendix diameter of at least 6 mm.', nullable=True, missing_values=('',), codes={'appendicitis': 'appendicitis', 'no appendicitis': 'no appendicitis'}),
    Field('Alvarado_Score', 'integer', 'Alvarado score based on clinical examination and laboratory information at admission.', nullable=True, missing_values=('',), unit='points'),
    Field('Paedriatic_Appendicitis_Score', 'integer', 'Pediatric Appendicitis Score based on the admission clinical examination and laboratory information. Original column spelling retained.', nullable=True, missing_values=('',), unit='points'),
    Field('Appendix_on_US', 'string', 'Whether the appendix could be visualized during the ultrasound examination.', nullable=True, missing_values=('',)),
    Field('Appendix_Diameter', 'number', 'Largest outer diameter of the appendix recorded on ultrasound during initial assessment.', nullable=True, missing_values=('',), unit='mm'),
    Field('Migratory_Pain', 'string', 'Migration of pain.', nullable=True, missing_values=('',)),
    Field('Lower_Right_Abd_Pain', 'string', 'Tenderness in right lower quadrant (RLQ).', nullable=True, missing_values=('',)),
    Field('Contralateral_Rebound_Tenderness', 'string', 'Pain on the opposite side when pressure is released during clinical examination.', nullable=True, missing_values=('',)),
    Field('Coughing_Pain', 'string', 'Cough tenderness.', nullable=True, missing_values=('',)),
    Field('Nausea', 'string', 'Nausea/vomiting.', nullable=True, missing_values=('',)),
    Field('Loss_of_Appetite', 'string', 'Anorexia.', nullable=True, missing_values=('',)),
    Field('Body_Temperature', 'number', 'Temperature measured at admission or after initial observation, by rectal or aural thermometer.', nullable=True, missing_values=('',), unit='°C'),
    Field('WBC_Count', 'number', 'White blood cell count from the admission hemogram.', nullable=True, missing_values=('',), unit='10³/µL'),
    Field('Neutrophil_Percentage', 'number', 'Neutrophil proportion from the admission differential blood count.', nullable=True, missing_values=('',), unit='%'),
    Field('Segmented_Neutrophils', 'number', 'Segmented neutrophil proportion from the admission differential blood count.', nullable=True, missing_values=('',), unit='%'),
    Field('Neutrophilia', 'string', 'Indicator based on a neutrophil fraction of at least 75 percent, from the admission differential.', nullable=True, missing_values=('',)),
    Field('RBC_Count', 'number', 'Red blood cell count from the admission hemogram.', nullable=True, missing_values=('',), unit='1/pL'),
    Field('Hemoglobin', 'number', 'Hemoglobin concentration from the admission hemogram.', nullable=True, missing_values=('',), unit='g/dL'),
    Field('RDW', 'number', 'Red cell distribution width from the admission hemogram.', nullable=True, missing_values=('',), unit='%'),
    Field('Thrombocyte_Count', 'integer', 'Platelet count from the admission hemogram.', nullable=True, missing_values=('',), unit='1/nL'),
    Field('Ketones_in_Urine', 'string', 'Ketones in urine.', nullable=True, missing_values=('',)),
    Field('RBC_in_Urine', 'string', 'Erythrocytes in urine.', nullable=True, missing_values=('',)),
    Field('WBC_in_Urine', 'string', 'White blood cells in urine.', nullable=True, missing_values=('',)),
    Field('CRP', 'number', 'C-reactive protein concentration measured from the admission blood sample.', nullable=True, missing_values=('',), unit='mg/L'),
    Field('Dysuria', 'string', 'Dysuria.', nullable=True, missing_values=('',)),
    Field('Stool', 'string', 'Stool.', nullable=True, missing_values=('',)),
    Field('Peritonitis', 'string', 'Peritonitis/abdominal guarding.', nullable=True, missing_values=('',)),
    Field('Psoas_Sign', 'string', 'Psoas sign.', nullable=True, missing_values=('',)),
    Field('Ipsilateral_Rebound_Tenderness', 'string', 'Pain on the same side when pressure is released during clinical examination.', nullable=True, missing_values=('',)),
    Field('US_Performed', 'string', 'Whether abdominal ultrasound was performed during the initial assessment or observation period.', nullable=True, missing_values=('',)),
    Field('US_Number', 'integer', 'Subject number used as the filename prefix for companion ultrasound images. An image view adds its own suffix. This column is incomplete.', nullable=True, missing_values=('',)),
    Field('Free_Fluids', 'string', 'Sonographic evidence of free intraperitoneal fluid.', nullable=True, missing_values=('',)),
    Field('Appendix_Wall_Layers', 'string', 'Structure and regularity of appendix wall layers on ultrasound.', nullable=True, missing_values=('',)),
    Field('Target_Sign', 'string', 'Target appearance of the appendix on an axial ultrasound view.', nullable=True, missing_values=('',)),
    Field('Appendicolith', 'string', 'Sonographic evidence of a calcified or hardened concretion in the appendix.', nullable=True, missing_values=('',)),
    Field('Perfusion', 'string', 'Blood flow to the appendix wall recorded at ultrasound.', nullable=True, missing_values=('',)),
    Field('Perforation', 'string', 'Signs of appendix perforation on ultrasound.', nullable=True, missing_values=('',)),
    Field('Surrounding_Tissue_Reaction', 'string', 'Ultrasound signs of inflammation in tissue around the appendix.', nullable=True, missing_values=('',)),
    Field('Appendicular_Abscess', 'string', 'Appearance of an appendiceal mass on ultrasound.', nullable=True, missing_values=('',)),
    Field('Abscess_Location', 'string', 'Location of abscess.', nullable=True, missing_values=('',)),
    Field('Pathological_Lymph_Nodes', 'string', 'Enlarged or inflamed abdominal lymph nodes on ultrasound.', nullable=True, missing_values=('',)),
    Field('Lymph_Nodes_Location', 'string', 'Reported abdominal location of abnormal lymph nodes on ultrasound.', nullable=True, missing_values=('',)),
    Field('Bowel_Wall_Thickening', 'string', 'Bowel wall edema or thickening seen on ultrasound.', nullable=True, missing_values=('',)),
    Field('Conglomerate_of_Bowel_Loops', 'string', 'Grouping of small-bowel loops on ultrasound, recorded as a sign of intra-abdominal inflammation.', nullable=True, missing_values=('',)),
    Field('Ileus', 'string', 'Sonographic signs of impaired intestinal movement or bowel dilatation.', nullable=True, missing_values=('',)),
    Field('Coprostasis', 'string', 'Sonographic signs of fecal impaction.', nullable=True, missing_values=('',)),
    Field('Meteorism', 'string', 'Sonographic findings of intestinal gas.', nullable=True, missing_values=('',)),
    Field('Enteritis', 'string', 'Sonographic findings suggestive of intestinal inflammation.', nullable=True, missing_values=('',)),
    Field('Gynecological_Findings', 'string', 'Abnormal gynecologic findings on the abdominal ultrasound.', nullable=True, missing_values=('',)),
)

DATASET = DatasetDefinition(
    dataset_id='regensburg-pediatric-appendicitis',
    version='1.0.0',
    title='Regensburg Pediatric Appendicitis Dataset',
    description='The retrospective cohort records pediatric admissions evaluated for suspected appendicitis at St. Hedwig Hospital, Regensburg, from 2016 to 2021.',
    homepage='https://doi.org/10.5281/zenodo.7711412',
    license='CC BY-NC 4.0',
    license_url='https://creativecommons.org/licenses/by-nc/4.0/',
    citation='Marcinkevičs et al. (2023), Regensburg Pediatric Appendicitis Dataset',
    download_description='The authors’ Zenodo deposit 7711412. Retrieve the provider file at https://zenodo.org/api/records/7711412/files/app_data.xlsx/content.',
    downloads=(
        Download(name='app_data.xlsx', url='https://zenodo.org/api/records/7711412/files/app_data.xlsx/content'),
    ),
    tables=(
        TableSpec(
            name='cases',
            source_file='app_data.xlsx',
            description='One pediatric admission assessed for suspected appendicitis.',
            fields=FIELDS,
            expected_rows=782,
        ),
    ),
    notes=(
        'The Data Summary sheet documents the stage, units and clinical meaning of the columns. US_Number is the source linkage to subject numbers in the companion image archive.',
        'The source diagnosis for conservatively managed cases incorporates visible measurements and clinical scores. Operated cases have histological confirmation.',
        'The package covers the clinical workbook’s All cases sheet. Ultrasound image files and the source split helper are outside the tabular scope.',
    ),
)


def read_tables(paths):
    """Read each declared source table in provider file order."""
    tables = {}
    for spec in (DATASET.tables[0],):
        frame = pd.read_excel(
            paths[spec.source_file], sheet_name='All cases',
            skiprows=0, nrows=None,
            engine='openpyxl', dtype=object, keep_default_na=False,
        )
        tables[spec.name] = frame
    return tables
