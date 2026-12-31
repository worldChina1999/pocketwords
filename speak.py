import subprocess,concurrent.futures,pathlib
def say(pair):
 i,w=pair
 out=pathlib.Path('speech',str(i)+'.aiff')
 if out.exists() and out.stat().st_size>5000:return
 subprocess.run(['say','-v','Daniel','-r','156','-o',str(out),w.replace('-',' ')],check=True,timeout=20)
 assert out.stat().st_size>5000,w
words=[x.split('\t')[0] for x in open('deck.tsv')]
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(say,enumerate(words)))
