import requests

def safe_get(url, headers=None, params=None, timeout=10):
    try:
        res = requests.get(url, headers=headers, params=params, timeout=timeout)
        if res.status_code != 200:
            return None
        return res.json()
    except Exception as e:
        print("HTTP ERROR:", e)
        return None