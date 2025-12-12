import numpy as np

def test_shapes(arr:np.array):
    if not len(arr.shape) == 3:              # testing (n,m,l), whereas the next tests if l=3
        raise ValueError(f'Your bitmap is not on the form (n,m,l), but {arr.shape}')
    
    if not arr.shape[-1]  == 3:              # testing (n,m,3)
        raise ValueError(f'Your bitmap is not on the form (n,m,3), but {arr.shape}')


def test_rgb_identical(arr:np.array):
    for i in range(1,arr.shape[-1]):
        if np.all(arr[:,:,0] == arr[:,:,i]):
            pass
        else:
            print('Warning: Not all RGB color channels are identical')

def test_max_min(arr:np.array):
    if not arr.max() == 255:
        print(f'Warning: Maximum value is not 255 but {arr.max()}')
    if not arr.min() == 0:
        print(f'Warning: Minimum value is not 0 but {arr.min()}')

    if arr.max() > 255:
        raise ValueError('Max value exceeding limits')
    if arr.min() < 0:
        raise ValueError('Minimum value less than 0')

def is_binary(arr:np.array):
    if not np.all((arr == 0) | (arr == 255)):
        print('FYI: This is not a binary bitmap. This is not a problem, but some pixels will be milled/deposited with a smaller dwell time. If you want to make it binary, try to threshold it.')

def test_dtype(arr: np.array):
    if arr.dtype != np.uint8:
        raise TypeError('dtype is not np.uint8!')
    

def run_tests(arr:np.array):
    """Takes in the *.bmp file as a numpy array and test a couple of formalities."""
    test_max_min(arr)
    test_rgb_identical(arr)
    is_binary(arr)
    test_dtype(arr)

