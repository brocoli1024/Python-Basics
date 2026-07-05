full_dot = '●'
empty_dot = '○'

def create_character(text, strength, iq, charisma):
    if type(text) is not str:
        return 'The character name should be a string'
    if text == '':
        return 'The character should have a name'
    if len(text) > 10:
        return 'The character name is too long'
    if ' ' in text:
        return 'The character name should not contain spaces'
    if type(strength) is not int or type(iq) is not int or type(charisma) is not int:
        return 'All stats should be integers'
    if strength < 1 or iq < 1 or charisma < 1:
        return 'All stats should be no less than 1'
    if strength > 4 or iq > 4 or charisma > 4:
        return 'All stats should be no more than 4'
    if strength + iq + charisma != 7:
        return 'The character should start with 7 points'

    str_dot = (full_dot * strength) + (empty_dot * (10 - strength))
    iq_dot = (full_dot * iq) + (empty_dot * (10 - iq))
    cha_dot = (full_dot * charisma) + (empty_dot * (10 - charisma))

    result = f'{text}\nSTR {str_dot}\nINT {iq_dot}\nCHA {cha_dot}'
    return result


character = create_character('ren', 4, 2, 1)
print(character)