import glob,os
from multiprocessing import Pool
from PIL import Image
from yazi import yazi
F={int(os.path.basename(f)[:4]):f for f in glob.glob('bl/**/*.png',recursive=True)}
def is_(i):
    j=min(F,key=lambda k:(abs(k-i),k));yazi(Image.open(F[j]).convert('RGB').resize((720,1280),Image.LANCZOS),i/30).save(f'out/{i:04d}.png')
if __name__=='__main__':
    print(len(F),'kare');assert F;os.makedirs('out',exist_ok=True);Pool().map(is_,range(360))
