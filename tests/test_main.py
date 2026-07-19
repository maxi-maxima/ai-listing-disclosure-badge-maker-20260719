from src.main import badge
def test_badge():
    b=badge('Flat',['kitchen.jpg'],True,['staged furniture']); assert b['disclosure_id']; assert 'AI' in b['label']
if __name__=='__main__': test_badge(); print('ok')
