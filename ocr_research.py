import easyocr as oc
import pyttsx3 as tts
engine=tts.init()
engine.setProperty('rate',125)
img_reader=oc.Reader(["en",])# this line creates an object for repetative usage however it could be ignore if 
image_path=input("enyter the path of file")#here is the path of image to be read 
output=img_reader.readtext(image_path) 
#print(output)
def text_extraction(out):
    text_extracted=[]
    for obj in out:
        text_extracted.append(obj[1])
    text_extractedstr=' '.join(text_extracted)
    return text_extractedstr
engine.say(text_extraction(output))
engine.runAndWait()
#print(text_extraction(output))