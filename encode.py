import sys,struct,audioop
sys.path.insert(0,'audioenv')
import lameenc
from pathlib import Path
out=Path('src/common/voice'); out.mkdir(exist_ok=True)
def convert(i,rate=16):
 b=Path('speech',str(i)+'.aiff').read_bytes()
 assert b[50:54]==b'twos'
 n=int.from_bytes(b[34:38],'big')
 assert len(b)==4096+n*2 and n>4000,(len(b),n)
 pcm=audioop.byteswap(b[4096:],2)
 peak=audioop.max(pcm,2)
 assert peak>250
 blocks=[j for j in range(0,len(pcm),440) if audioop.rms(pcm[j:j+440],2)>peak*.003]
 pcm=pcm[max(0,blocks[0]-880):blocks[-1]+3080]
 pcm=audioop.mul(pcm,2,29000/peak)
 enc=lameenc.Encoder(); enc.set_in_sample_rate(22050); enc.set_out_sample_rate(16000); enc.set_bit_rate(rate); enc.set_channels(1); enc.set_quality(2)
 mp3=enc.encode(pcm)+enc.flush()
 (out/(str(i)+'.mp3')).write_bytes(mp3)
 return len(mp3)
if __name__=='__main__':
 for i in range(2000):
  if not (out/(str(i)+'.mp3')).exists():convert(i)
