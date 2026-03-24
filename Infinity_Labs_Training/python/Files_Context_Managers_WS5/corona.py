def corona(file_path):
    with open(file_path, 'r') as f:
        lines_lst = [line.rstrip().split(',') for line in f.readlines()]
    age_idx = lines_lst[0].index('Age')
    is_vac_idx = lines_lst[0].index('Is_vaccinated')
    vacinated = [int(line[age_idx]) for line in lines_lst if line[is_vac_idx] == 'Y']
    unvacinated = [int(line[age_idx]) for line in lines_lst if line[is_vac_idx] == 'N']
    print("Vacinated - Max age: {0}, Min age: {1}".format(max(vacinated), min(vacinated)))
    print("Unvacinated - Max age: {0}, Min age: {1}".format(max(unvacinated), min(unvacinated)))
    hosp_idx = lines_lst[0].index('Length_of_hospitalization')
    hosp_len = [int(line[hosp_idx]) for line in lines_lst[1::]]
    print("Hospitalization average: ", (sum(hosp_len) / len(hosp_len)))

def filter_file(file_path, data_type):
    with open(file_path, 'r') as f:
        lines_lst = [line.rstrip().split(',') for line in f.readlines()]
    type_idx = lines_lst[0].index(data_type)
    with open("filtered_corona.txt", 'w') as f:
        filtered_lst = [line[type_idx] + "\n" for line in lines_lst]
        f.writelines(filtered_lst)



f_path = "/home/afik/git/python/Files_Context_Managers_WS5/corona.csv"
corona(f_path)
d_type = input("Enter the filtered data you want: ")
filter_file(f_path, d_type)
