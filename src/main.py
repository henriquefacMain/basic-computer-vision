import cv2 as cv
from util.color_limits import get_limits
from PIL import Image
# definição da cor

yellow = [0, 255, 255] # yellow in BGRcolorspace

cap = cv.VideoCapture(0)

# testar acesso a camera

if not cap.isOpened():
    raise ValueError("Não foi possível detectar a camera")

while True:
    ret, frame = cap.read()

    # Converter do espaço de cor BGR para  o RGB

    hsvImage = cv.cvtColor(frame, cv.COLOR_BGR2HSV)


    # Definir uma mascara para os pixeis que pertencem ao intervalo de cor desejado

    lowerlimit, upperlimit = get_limits(color=yellow)

    mask = cv.inRange(hsvImage, lowerlimit, upperlimit)

    # Transformar para uma imagem PIL

    mask_ = Image.fromarray(mask)

    # Contorno

    bbox = mask_.getbbox()

    if bbox is not None:

        x1, y1, x2, y2 = bbox

        frame = cv.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 5)


    cv.imshow('frame', frame)
    
    if cv.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()

cv.destroyAllWindows()