import responder
"""module名ミス"""
import random
import dictionary
class Pityna(object):
    """
    ピティナのクラス
     Attrbutes:
            name(str):Pitynaオブジェクトの名前を保持
            dictionary(obj:Dictionary):辞書オブジェクトを保持
            res_repeat(obj:RepeatResponder):おうむ返し用のレスポンダーオブジェクトを保持
            res_random(obj:RandomResponder):ランダム応答用のレスポンダーオブジェクトを保持
            res_pattern(obj:PatternResponder):パターン応答用のレスポンダーオブジェクトを保持
        
    """
    def __init__(self, name):
        self.name = name
        self.dictionary = dictionary.Dictionary()
        #Emotionを生成
        self.emotion = Emotion(self.dictionary.pattern)
        #RepeatResponderを生成
        self.res_repeat =responder.RepeatResponder('Repeat?')
        #RandomResponderを生成
        self.res_random = responder.RandomResponder(
            'Random',self.dictionary.random)
        #PatternResponderを生成
        self.res_pattern = responder.PatternResponder(
            'Pattern',self.dictionary)

    def dialogue(self, input):
        """
        入力テキストに対してレスポンダーの応答を返す
        """
        #Emotionを更新
        self.emotion.update(input)
        x = random.randint(1,100)

        if x <= 60:
            self.responder=self.res_pattern
        elif 61 <=x <= 90:
            self.responder=self.res_random
        else:
            self.responder=self.res_repeat
        return self.responder.response(input,self.emotion.mood)
    

    def get_responder_name(self):
        """
        レスポンダーの名前を返す
        """
        return self.responder.name

    def get_name(self):
        """
        ピティナの名前を返す
        """
        return self.name

class Emotion:
    """ピティナの感情モデル
    
    Attrbutes:
        pattern(PatternItemのlist):[PatternItem1,PatternItem2,...]のリストを保持
        mood(int):ピティナの感情値を保持
    
    """
    MOOD_MIN = -15
    MOOD_MAX = 15
    MOOD_RECOVERY = 0.5
    def __init__(self,pattern):
        """インスタンス変数patternとmoodを初期化する"""
        self.pattern = pattern
        self.mood = 0

    def update(self,input):
        """入力テキストに応じて感情値を更新する"""
        if self.mood < 0:
            self.mood += Emotion.MOOD_RECOVERY
        elif self.mood > 0:
            self.mood -= Emotion.MOOD_RECOVERY

        #パターン辞書の各行の正規表現をユーザーの発言に繰り返しパターンマッチさせる
        #マッチした場合はadjust_mood()で期限値を変動する
        for ptn_item in self.pattern:
            if ptn_item.match(input):
                self.adjust_mood(ptn_item.modify)
                break

    def adjust_mood(self,val):
        """機嫌値を増減させるメソッド
        Arge:
            val(int):機嫌増減値

        """
        self.mood += val
        if self.mood < Emotion.MOOD_MIN:
            self.mood = Emotion.MOOD_MIN
        elif self.mood > Emotion.MOOD_MAX:
            self.mood = Emotion.MOOD_MAX





print(responder.__file__)
print(dir(responder))
