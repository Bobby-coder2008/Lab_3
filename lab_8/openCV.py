import cv2

def first_task(link):
    img = cv2.imread(link)
    old_size = (img.shape[1], img.shape[0])
    new_size = (img.shape[1] * 2, img.shape[0] * 2)
    img = cv2.resize(img, new_size)
    cv2.imshow('img', img)

    cv2.waitKey(0)  
    cv2.destroyAllWindows()

def second_task():
    def video_proc():
        down_points = (500,500)
        cap = cv2.VideoCapture(0)
        counter_hit_left_area = 0
        counter_hit_right_area = 0
        hit_right_area_old = True
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            frame = cv2.resize(frame, down_points, interpolation=cv2.INTER_AREA)
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray = cv2.GaussianBlur(gray, (21, 21), 0)
            re, thresh = cv2.threshold(gray, 110, 255, cv2.THRESH_BINARY_INV)

            contours, hierarchy = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

            if len(contours) > 0:
                c = max(contours, key=cv2.contourArea)
                x, y, w, h = cv2.boundingRect(c)
                if x+w//2 > 250:
                    hit_right_area = True
                elif x+w//2 <= 250:
                    hit_right_area = False

                if hit_right_area and hit_right_area != hit_right_area_old:
                    counter_hit_right_area += 1
                elif hit_right_area == False and hit_right_area != hit_right_area_old:
                    counter_hit_left_area += 1

                hit_right_area_old = hit_right_area
                cv2.putText(frame, f"Object: right:{counter_hit_right_area - 1} left :{counter_hit_left_area}",
                            (x, y -10), cv2.FONT_HERSHEY_PLAIN, 1, (0, 255, 0), 2, cv2.LINE_AA)
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

            cv2.imshow('cam', frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        cap.release()

print(first_task('lab_8/variant-6.png'))
second_task()