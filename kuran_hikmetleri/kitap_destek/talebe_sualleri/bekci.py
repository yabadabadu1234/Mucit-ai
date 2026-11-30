"""Bekçi: ajanlar dururken uyandırır. Antigravity'ye xdotool ile 'devam et' yazar, opencode döngüsü ölmüşse yeniden kaldırır."""
import json, os, subprocess, time, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ILERLEME = os.path.join(HERE, 'veritabani', 'ILERLEME.json')
LOG = '/tmp/bekci.log'
ESIK = 20 * 60
SON_UYANDIRMA = 0
SON_SAYFA = None


def log(m):
    open(LOG, 'a').write('%s %s\n' % (time.strftime('%H:%M:%S'), m))


def antigravity_uyandir():
    env = dict(os.environ, DISPLAY=':99')
    subprocess.run(['xdotool', 'key', 'ctrl+l'], env=env)
    time.sleep(1)
    subprocess.run(['xdotool', 'type', '--delay', '8', 'devam et: KAIDELER.md ve SUAL_MAHIYETI.md kaidelerine gore kaldigin sayfadan surdur; ILERLEME.json cilt_1 kaydini guncel tut.'], env=env)
    time.sleep(1)
    subprocess.run(['xdotool', 'key', 'Return'], env=env)
    log('antigravity uyandirildi')


def opencode_calisiyor():
    return subprocess.run(['pgrep', '-f', 'opencode_dongu.sh'], capture_output=True).returncode == 0


def main():
    global SON_UYANDIRMA
    while True:
        try:
            d = json.load(open(ILERLEME, encoding='utf-8'))
            mt = os.path.getmtime(ILERLEME)
            if time.time() - mt > ESIK and time.time() - SON_UYANDIRMA > ESIK:
                antigravity_uyandir()
                SON_UYANDIRMA = time.time()
            if not opencode_calisiyor():
                c2 = d.get('cilt_2', {}).get('son_biten_sayfa', 0)
                subprocess.Popen(['nohup', 'bash', os.path.join(HERE, 'opencode_dongu.sh'), '2', str(c2 + 1), '1067'], stdout=open('/tmp/opencode_dongu.out', 'a'), stderr=subprocess.STDOUT, start_new_session=True)
                log('opencode dongusu baslatildi cilt 2 sayfa %d' % (c2 + 1))
        except Exception as e:
            log('hata %r' % (e,))
        time.sleep(120)


if __name__ == '__main__':
    main()
