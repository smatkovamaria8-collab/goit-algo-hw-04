from pathlib import Path

# #Exercise 1
# def total_salary(path):
#     try:
#         with open(path, 'r', encoding= "utf-8") as salary_file:
#             list_salary = salary_file.readlines()
#             new_list = []
#             for item in list_salary:
#                 name, salary = item.split(',')
#                 new_list.append(int(salary.strip()))
#                 sum_salary = sum(new_list)
#                 avg_salary = sum_salary/len(new_list)
#             return f'The sum of salaries: {sum_salary}\nThe average salary: {round(avg_salary)}'
#     except FileNotFoundError:
#         print('File not found.')

# print(total_salary('salaries.txt'))

# #Exercise 2

# def get_cats_info(path):
#     try:
#         with open(path, 'r', encoding= "utf-8") as cat_file:
#             cat_list = []
#             cats_together = cat_file.readlines()
#             for cat in cats_together:
#                 id_num, cat_name, cat_age = cat.split(',')
#                 cat_list.append({"id": id_num, "name": cat_name, "age": cat_age.strip()})
#             return cat_list
#     except FileNotFoundError:
#         print('File not found.')

# print(get_cats_info('cats_info.txt'))

#Exercise 3: I've tried ahahah

# import sys
# import colorama
# root = Path(__file__).parent

# my_path = Path(sys.path[0])

# def directories_of_path(my_path):
#     try:
#         for path in my_path.iterdir():
#             if path.is_dir():
#                 print(f'{colorama.Fore.RED} {path.relative_to(root)}')
#             elif path.is_file():
#                 print(f"{colorama.Fore.BLUE} {path.relative_to(root)}")
#             else:
#                 print("File is neither directory nor file")
#     except FileNotFoundError:
#         print("File not found.")

# print(directories_of_path(my_path))

#Exercise 4



