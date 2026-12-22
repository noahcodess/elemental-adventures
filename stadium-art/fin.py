import cv2,numpy as np,sys
im=cv2.imread(sys.argv[1]).astype(np.float32)/255;W=im.shape[1]
br=np.maximum(0,im-.62)/.38;g=sum(cv2.GaussianBlur(br,(0,0),s*W/1400)*w for s,w in((3,.10),(12,.10),(40,.09)));im=1-(1-im)*(1-np.clip(g,0,1))
l=im@np.array([.114,.587,.299],np.float32);im=l[...,None]+(im-l[...,None])*1.16;b=cv2.GaussianBlur(im,(0,0),1);im=np.clip(im+.3*(im-b),0,1);cv2.imwrite(sys.argv[2],(im*255+.5).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,90])
