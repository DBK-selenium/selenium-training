from openpyxl import Workbook
## initialize the Excel file
Workbook = Workbook()
## initialize worksheet
worksheet = Workbook.active
## set the worksheet(optional)
worksheet.title = 'personal_data'
##enter the data
worksheet['A1'] = 'name'
worksheet['B1'] = 'place'
worksheet['C1'] = 'phone_num'
worksheet['D1'] = 'email_id'

##
data_list = [
    ['Shawn','chennai','9635218520','shawn@gmail.com'],
    ['Akhil','punjab','9985464546','Akhil@gmail.com'],
    ['Dominic','delhi','9638527410','Domnic@gmail.com'],
    ['Vijay','chennai','9876543210','Vijay@gmail.com']
]

for data in data_list:
    worksheet.append(data)

Workbook.save('M15_candidates data.xlsx')