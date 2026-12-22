from pe import *
import prep_up as PU
im = cv2.imread("ref/th1.png")[:, :, ::-1]; im = PU.up(im); H0, W0 = im.shape[:2]; s = 1280 / W0; im = cv2.resize(im, (1280, int(H0 * s)), interpolation=cv2.INTER_AREA)[:720].astype(np.float32)
hsv = cv2.cvtColor(np.clip(im, 0, 255).astype(np.uint8), cv2.COLOR_RGB2HSV).astype(np.float32); hsv[..., 1] = np.clip(hsv[..., 1] * 1.25, 0, 255); im = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB).astype(np.float32); im = (im - 128) * 1.08 + 134
yy, xx = np.mgrid[:720, :1280].astype(np.float32); k = 1280 / 1344
for x, y in ((934, 299), (1143, 291)):
    d = np.hypot(xx - x * k, yy - y * k); im += (np.clip(1 - d / 130, 0, 1) ** 2.4)[..., None] * np.array((60, 255, 90)) * .9 + (np.clip(1 - d / 26, 0, 1) ** 1.0)[..., None] * 230
d = np.hypot((xx - 348 * k) / 1.8, yy - 208 * k); im += (np.clip(1 - d / 160, 0, 1) ** 2)[..., None] * np.array((120, 255, 150)) * .9
im = np.clip(im, 0, 255).astype(np.uint8)
tx(im, "LUZ", 215, 330, 385, WHITE, 16); tx(im, "VAMPIRA", 235, 355, 595, (255, 226, 0), 17, maxw=680)
cv2.imwrite("thumb.jpg", im[:, :, ::-1], [1, 92])
