def create_data(path_file):  
    with open('data.txt', 'r', encoding='utf-8') as f:
        return f.readlines()
    
def normalize(data):
    lst = []
    for line in data:
        line = line.strip()
        if line:
            lst.append(line)
    return lst

def filter_rows(data, substr):
    fdata = []
    for line in data:
        if substr in line:
            sentences = line.split('.')
            for sentence in sentences:
                if substr in line:
                    fdata.append(sentence)
            
    return fdata
    
def analize(data, substr):
    fdata = filter_rows(data, substr)
    res = []
    for line in fdata:
        row = line.split(substr)     
        res.append(f'{substr + row[-1]}: {row[:]}')
def create_result(data):
    pass      

def main():
    path = 'data.txt'
    data = create_data(path)
    data = normalize(data)
    res = analize(data, 'https://')
    print(data)
main()