"""
Module Name: JSON_Parser.py
Description: Input - JSON File (*.json), Output - Python structured object.
Author: Afik Yarimi
Created: 14/11/2025
"""

import re
from collections import namedtuple

separator_symbols = {'{', '}', ':', ',', '[', ']'}
booleans = {'True', 'False'}
states = {'Init', 'String'}
Token = namedtuple('Token', ['type', 'value'])

def is_int(value):
    """
    Returns true if input is int, otherwise raises ValueError
    """
    try:
        int(value)
        return True
    except:
        raise ValueError('JSON file not valid')

def init_next_state(entry):
    """"
    Returns str: Init next state.
    """
    match entry:
        case '"':
            return 'String'
        case _ if entry in separator_symbols.union(booleans) or is_int(entry):
            return 'Init'

def string_next_state(entry):
    """"
    Returns str: String Next State.
    """
    match entry:
        case '"':
            return 'Init'
        case _:
            return 'String'

def lexer_generator(tokens):
    """"
    Input - Raw tokens.
    Output - Tokens with attributes of type, value.
    """
    tranisition_table = {'Init': init_next_state, 'String': string_next_state}
    cur_state = 'Init'
    string_val = ""
    for token in tokens:
        match cur_state:
            case 'String':
                match token:
                    case _ if token != '"':
                        string_val += token
                    case _:
                        yield Token('String', string_val)
                        string_val = ""
            case 'Init':
                match token:
                    case ':':
                        yield Token('Colon', token)
                    case ',':
                        yield Token('Comma', token)
                    case '{' | '}':
                        yield Token('CurlyBracket', token)
                    case '[' | ']':
                        yield Token('Bracket', token)
                    case 'True' | 'False':
                        yield Token('Boolean', token == 'True')
                    case '"':
                        pass
                    case _ if isinstance(int(token), int):
                        yield Token('Number', int(token))
                    case _:
                        yield Token('String', string_val)
                        string_val = ""
        cur_state = tranisition_table[cur_state](token)

def text_separator(text):
    """"
    Return: List of raw text based on json relevant regex.
    """
    pattern = r"([\s]+)|((?<!\\)[:\{\}'\",\[\]])"
    return re.split(pattern, text)

def tokens_separator(splitted_text):
    """"
    Returns list of the relevant elements to the lexer out of splitted text
    """
    tokens = [token for token in splitted_text if token and token != '\n  ']
    tokens = [re.sub(r'\\(["bfnrtu])', lambda m: m.group(1), token) for token in tokens]
    no_spaces_tokens = []
    quote_count = 0
    for token in tokens:
        if token == '"':
            quote_count += 1
            no_spaces_tokens.append(token)
        elif token.isspace() and quote_count % 2 == 0:
            continue
        else:
            no_spaces_tokens.append(token)
    return no_spaces_tokens

def read_file_content(file_path):
    with open(file_path) as file:
        return file.read()

def get_lexer_generator(file_path):
    text = read_file_content(file_path)
    splitted_text = text_separator(text)
    tokens = tokens_separator(splitted_text)
    return lexer_generator(tokens)

def parse(lex_gen):
    """"
    The JSON Parser main function - gets the lexer generator and return objects list.
    """
    objects = []
    for type, value in lex_gen:
        match type:
            case 'CurlyBracket':
                match value:
                    case '{':
                        objects.append(parse_dct_object(lex_gen))
                    case '}':
                        raise ValueError("'}' Before '{'")
            case 'Bracket':
                match value:
                    case '[':
                        objects.append(parse_lst_object(lex_gen))
                    case ']':
                        raise ValueError("']' Before '['")
    return objects

def parse_lst_object(lex_gen):
    """"
    Gets the lexer generator after the "[" token was yielded and returns list object.
    """
    lst = []
    for type, value in lex_gen:
        match type:
            case 'CurlyBracket':
                match value:
                    case '{':
                        lst.append(parse_dct_object(lex_gen))
                        if is_end_lst(lex_gen):
                            break
                    case '}':
                        raise ValueError("'}' Before '{'")
            case 'Bracket':
                match value:
                    case '[':
                        lst.append(parse_lst_object(lex_gen))
                        if is_end_lst(lex_gen):
                            break
                    case ']':
                        break
            case _ if type in ['String', 'Number', 'Boolean']:
                lst.append(value)
                if is_end_lst(lex_gen):
                    break
    return lst

def is_end_lst(lex_gen):
    """"
    Helper function to prevent code duplication in parse lst function, returns True if all the elements were yielded
    otherwise False. Raises error if list was not written properly to json file.
    """
    sep = next(lex_gen)
    if sep.value not in [',', ']']:
        raise ValueError('List not properly written on the JSON file')
    elif sep.value == ']':
        return True
    return False

def parse_dct_object(lex_gen):
    """"
    Gets the lexer generator after the "{" token was yielded and returns dict object.
    """
    dct = {}
    while True:
        key, colon, value = next(lex_gen), next(lex_gen), next(lex_gen)
        if (key.type != 'String') or (colon.value) != ':':
            raise ValueError('Key Value Pair Error')
        if value.value == '{':
            dct[key.value] = parse_dct_object(lex_gen)
        elif value.value == '[':
            dct[key.value] = parse_lst_object(lex_gen)
        elif value.type not in ['String', 'Number', 'Boolean']:
            raise ValueError('Key Value Pair Error')
        else:
            dct[key.value] = value.value
        sep = next(lex_gen)
        if sep.value == '}':
            break
    return dct

def parse_json_file(file_path):
    return parse(get_lexer_generator(file_path))

def main():
    file_path = 'simple_object.json'
    objects_lst = parse_json_file(file_path)
    a = 5

if __name__ == '__main__':
    main()