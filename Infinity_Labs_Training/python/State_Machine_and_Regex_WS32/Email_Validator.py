states = {'Init', 'Username', 'At', 'Domain', 'Suffix', 'Error'}
inputs = {'c', 'not c', '@', '.'}
init_state = 'Init'
final_states = {'Suffix'}

transition_table = {('Init', 'c'): 'Username', ('Init', 'not c'): 'Error', ('Init', '@'): 'Error', ('Init', '.'): 'Error',
                    ('Username', 'c'): 'Username', ('Username', 'not c'): 'Error', ('Username', '@'): 'At', ('Username', '.'): 'Error',
                    ('At', 'c'): 'Domain', ('At', 'not c'): 'Error', ('At', '@'): 'Error', ('At', '.'): 'Error',
                    ('Domain', 'c'): 'Domain', ('Domain', 'not c'): 'Error', ('Domain', '@'): 'Error', ('Domain', '.'): 'Suffix',
                    ('Suffix', 'c'): 'Suffix', ('Suffix', 'not c'): 'Error', ('Suffix', '@'): 'Error', ('Suffix', '.'): 'Error',
                    ('Error', 'c'): 'Error', ('Error', 'not c'): 'Error', ('Error', '@'): 'Error', ('Error', '.'): 'Error'}

word_chars = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-'
char_dict = {c:'c' for c in word_chars}
char_dict['@'] = '@'
char_dict['.'] = '.'

def is_valid_email(email):
    cur_state = init_state
    for c in email:
        input = char_dict.get(c, 'not c')
        cur_state = transition_table[(cur_state, input)]
    return True if cur_state in final_states else False

accepted = ['Afik@gmail.com']
not_accepted = ['Nothing', 'Afik@@gmail.com', 'Afik@.com', 'Afik@gmail.co.il', '']
for email in accepted + not_accepted:
    print(is_valid_email(email))