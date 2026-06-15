import brainfuck

def read_ook(filename:str):
    try:
        with open(filename,'r') as f:
            return f.read()
    except FileNotFoundError:
        print(f"File {filename} not found")
        return ""

def judge_ook(text:str,ook_dict):
    text = text.replace('\n',' ').strip()+' '
    if len(text) % 10 == 0:
        tmp = [text[i:i+10] for i in range(0,len(text),10)]
        return ''.join(filter(lambda x: x in list(ook_dict.values()), tmp))
    return ''

def ook_decode(text:str,ook_dict):
    text = judge_ook(text,ook_dict)
    ookdict = {v:k for k,v in ook_dict.items()}
    code = ''
    for i in range(0,len(text),10):
        code += ookdict[text[i:i+10]]
    return code

if __name__ == "__main__":
    ook_dict1 ={
            '>':'Ook. Ook? ',
            '<':'Ook? Ook. ',
            '+':'Ook. Ook. ',
            '-':'Ook! Ook! ',
            '.':'Ook! Ook. ',
            ',':'Ook. Ook! ',
            '[':'Ook! Ook? ',
            ']':'Ook? Ook! ',
    }
    code1 = ook_decode(read_ook('ook.txt'),ook_dict1)
    brainfuck.evaluate(code1)