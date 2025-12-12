import numpy as np
from PIL import Image
import tests
import matplotlib.pyplot as plt

def numpy_to_bmp(arr: np.array, fname:str=None):
    """Converts a (n,m) numpy array to bmp file. Assumes that the numpy array has values in the interval [0,1]"""
    assert len(arr.shape) == 2
    assert arr.min()==0 
    assert arr.max()==1
    img = np.zeros((*arr.shape, 3))

    img[:,:,0] = arr
    img[:,:,1] = arr
    img[:,:,2] = arr
    pilimg = Image.fromarray(np.uint8(img*255))
    if fname is None:
        return pilimg
    pilimg.save(fname)
    img = plt.imread(fname)
    print('Test starting')
    tests.run_tests(img)
    print('Test ended')

from mpl_toolkits.axes_grid1.anchored_artists import AnchoredSizeBar
import matplotlib.font_manager as fm
import matplotlib.patheffects as patheffects

def plot_with_scalebar(pixel_size, size_scalebar, label_scalebar, ax, vertical_size, axes=False):
    if not axes:
        ax.axis('off')
    fontprops = fm.FontProperties(size=18)
    scalebar_kwargs = {'size': size_scalebar/pixel_size,
                        'label': f'{size_scalebar} {label_scalebar}',
                        'loc': 4,
                        'frameon': False,
                        'color': 'white',
                        'size_vertical': vertical_size,
                        'label_top': False,
                        'fontproperties': fontprops}
    scalebar0 = AnchoredSizeBar(transform=ax.transData, **scalebar_kwargs)
    scalebar0.txt_label._text.set_path_effects([patheffects.withStroke(linewidth=1, foreground='black', capstyle="round")])
    ax.add_artist(scalebar0)