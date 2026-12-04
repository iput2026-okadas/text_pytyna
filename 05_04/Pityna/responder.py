import random
import re


class Responder(object):
    """応答クラスのスーパークラス"""
    def __init__(self, name):
        """responderオブジェクトの名前をnameに格納"""
        self.name = name

    def response(self, input,mood):
        """オーバーライドを前提としたresponse()メソッド
        
        Args:
            input(str):ユーザーの入力テキスト
            mood(int):現在の機嫌値

        Returns:
            str:応答フレーズ
        """
        return ''


class RepeatResponder(Responder):
    """おうむ返し用のサブクラス"""
    def __init__(self, name):
        super().__init__(name)

    def response(self, input, mood):
        """response()をオーバーライド、おうむ返しの返答をする"""
        return '{}って何？'.format(input)


class RandomResponder(Responder):
    """ランダムな応答のためのサブクラス
    Ards:
        input(str):ユーザーの入力テキスト
        mood(int):現在の機嫌値
    """

    def __init__(self, name,dic_random):
        super().__init__(name)
        self.random = dic_random

    def response(self, input, mood):
        return random.choice(self.random)

class PatternResponder(Responder):
    """パターンに反応するためのサブクラス
    
    Ards:
        input(str):ユーザーの入力テキスト
        mood(int):現在の機嫌値
    """
    def __init__(self,name,dictionary):
        super().__init__(name)
        self.dictionary = dictionary

    def response(self,input,mood):
        """パターンにマッチした場合に応答フレーズを抽出して返す
        Args:
            input(str):ユーザーの入力テキスト
            mood(int):現在の機嫌値"""
        resp = None
        for ptn_item in self.dictionary.pattern:
            m= ptn_item.match(input)
            if m:
                resp = ptn_item.choice(mood)
                if resp!= None:
                    return re.sub('%match%',m.group(),resp)
        return random.choice(self.dictionary.random)