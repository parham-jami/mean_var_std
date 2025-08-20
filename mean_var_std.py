import numpy as np

def calculate(list):
    if len(list) < 9 :
        raise ValueError("List must contain nine numbers.")
    arr = np.array(list).reshape(3,3)

    calculations = {
                    'mean': [],
                    'variance': [],
                    'standard deviation': [],
                    'max': [],
                    'min': [],
                    'sum': []
                }
    
    for mode in [0, 1, None]:
        calculations['mean'].append(arr.mean(axis=mode).tolist())
        calculations['variance'].append(arr.var(axis=mode).tolist())
        calculations['standard deviation'].append(arr.std(axis=mode).tolist())
        calculations['max'].append(arr.max(axis=mode).tolist())
        calculations['min'].append(arr.min(axis=mode).tolist())
        calculations['sum'].append(arr.sum(axis=mode).tolist())

    return calculations