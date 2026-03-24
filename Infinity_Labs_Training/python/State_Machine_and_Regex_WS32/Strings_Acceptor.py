states = {'Init', 'Error', 'Wait', 'Valid'}
inputs = {'0', '1'}
init_state = 'Init'
final_state = {'Valid'}

transition_table = {('Init', '0'): 'Wait', ('Init', '1'): 'Error',
                    ('Wait', '0'): 'Valid', ('Wait', '1'): 'Wait',
                    ('Error', '0'): 'Error', ('Error', '1'): 'Error',
                    ('Valid', '0'): 'Valid', ('Valid', '1'): 'Wait'}

def is_accepted_str(bits):
    cur_state = init_state
    for bit in bits:
        if bit not in inputs:
            raise ValueError('String has to contain only 0 / 1 bits as string')
        cur_state = transition_table[(cur_state, bit)]
    return True if cur_state == 'Valid' else False

accepted = ['00', '01110', '0101010']
non_accepted = ['0', '01', '10001', '101010', '00a0']
for string in accepted + non_accepted:
    print(is_accepted_str(string))