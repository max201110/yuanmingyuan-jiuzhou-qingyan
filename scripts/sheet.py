from PIL import Image
import sys
im=Image.new('RGB',(1440,1080))
for i,j in enumerate([1,143,206,254,280,325,366,400,429,466,512,542,561,586,628,716]):
 a=Image.open(('renders/' if len(sys.argv)>1 else 'preview/')+f'{j:04}.jpg');im.paste(a.resize((360,202)),(i%4*360,i//4*203))
im.crop((0,0,1440,812)).save('sheet.jpg',quality=94)
