import os
import random
import re

class Dictionary(object):
    """ランダム辞書とパターン辞書のデータをインスタンス変数に格納するクラス
    
    Attrbutes:
        random(strのlist):
            ランダム辞書のすべてのフレーズを格納したリスト
            [フレーズ1,フレーズ2,...]

        pattern(PatternItemのlist):
            [PatternItem1,PatternItem2,...]のリストを保持
        """

    def __init__(self):
        """Dictionaryオブジェクトの初期化処理"""
        #ピティナのランダム辞書作成
        self.random = self.make_random_list()
        #パターン辞書一行データを格納したPatternItemオブジェクトのリスト作成
        self.pattern = self.make_pattern_dictionary()

    def make_random_list(self):
        """ランダム辞書ファイルのデータを読み込んでリストrandomに格納

        Returns:
            list:ランダム辞書の応答フレーズを格納したリスト
        """
        #random
        path = os.path.join(os.path.dirname(__file__),'dics','random.txt')

        rfile = open(path,'r',encoding ='utf_8')
        #各行を要素としてリスト格納
        r_lines = rfile.readlines() #全行を読み、1行を1要素とするリストにする
        #rfile.readlines()はPython標準のやつ

        rfile.close()
        #末尾の改行と空白文字を取り除いてリストrandom_listに格納
        random_list =[]
        for line in r_lines:
            str =line.rstrip('\n')
            if(str!=''):
                random_list.append(str)
        return random_list

    def make_pattern_dictionary(self):
        """パターン辞書ファイルのデータを辞書オブジェクトpatternに格納

        Returns:
            PatternItemのlist:PatternItemはパターン辞書一行のデータを持つ
        """
        path = os.path.join(os.path.dirname(__file__),'dics','pattern.txt')
        #Pattern辞書オープン
        pfile = open(path,'r',encoding='utf_8')
        #各行を要素としてリスト追加
        p_lines = pfile.readlines()

        pfile.close()
        #末尾の改行と空白文字を取り除いてリストpattern_listに格納
        pattern_list = []
        for line in p_lines:
            str = line.rstrip('\n')
            if(str!=''):
                pattern_list.append(str)

        #パターン辞書の各行をタブで切り分けて以下の変数に格納
        #ptn　パターン辞書一行の正規表現パターン
        #prs　パターン辞書一行の応答フレーズグループ
        #ptn,prsを引用してpatteritemオブジェクトを一個生成しPatternitem_listに格納
        patternitem_list = []
        for line in pattern_list:
            ptn, prs=line.split('\t')#多重 代入
            patternitem_list.append(PatternItem(ptn, prs))
        return patternitem_list

class PatternItem:
    """パターン辞書の一行のデータを保持するクラス
    
    Attrbutes:
        pattern(str):パターン辞書一行の正規表現パターン
        phrases(str):パターン辞書一行の応答フレーズグループ
        modify(int):感情値の変動値
    """
    SEPARATOR = '^((-?\d+)##)?(.*)$'
    def __init__(self,pattern,phrases):
        """PatternItemオブジェクトの初期化処理"""
        self.init_modifypattern(pattern)
        self.init_phrases(phrases)

    def init_modifypattern(self,pattern):
        """インスタンス変数modify(int),pattern(str)の初期化を行う
        パターン辞書一行の正規表現パターンにSEPARATORをパターンマッチさせる
        マッチ結果のリストから機嫌変動値と正規表現パターンを取り出し、インスタンス変数modifyとpatternに格納する
        
        Args:
            pattern(str):パターン辞書一行の正規表現パターン
        """
        #辞書のパターンの部分にSEPARATORをパターンマッチさせる
        m = re.findall(PatternItem.SEPARATOR, pattern)
        self.modify = 0
        if m[0][1]:
            self.modify = int(m[0][1])
        self.pattern = m[0][2]

    def init_phrases(self,phrases):
        """インスタンス変数phrases(dictのlist)の初期化を行う
        パターン辞書の応答フレーズグループにSEPARATORをパターンマッチさせる。
        マッチ結果のリストから必要機嫌値と応答フレーズを取り出して
        {'need':必要機嫌値,'phrase':応答フレーズ}の辞書オブジェクトを作成し
        インスタンス変数phrasesに格納する        
        Args:
            phrases(str):パターン辞書一行の応答フレーズグループ
        """
        self.phrases = []
        dic ={}
        for phrase in phrases.split('|'):
            m = re.findall(PatternItem.SEPARATOR,phrase)
            dic['need'] = 0
            if m[0][1]:
                dic['need'] = int(m[0][1])
            dic['phrase'] = m[0][2]
            self.phrases.append(dic.copy())

    def match(self,str):
        """入力テキストに対してパターンマッチを行う
        
        Args:
            str(str):ユーザーの入力テキスト

        Returns:
            bool:マッチした場合はTrue、マッチしなかった場合はFalseを返す
        """
        return re.search(self.pattern,str)

    def choice(self,mood):
        """現在の機嫌値と必要機嫌値を比較し、適切な応答フレーズを抽出
        Args:
            mood(int): 現在の機嫌値

        Returns:
            str: 必要機嫌値をクリアした応答フレーズのリストからランダムチョイスした応答
            None:必要機嫌値をクリアした応答フレーズがない場合
        """
        choice =[]
        for p in self.phrases:
            if (self.suitable(p['need'],mood)):
                choice.append(p['phrase'])
        if (len(choice) == 0):
            return None
        return random.choice(choice)

    def suitable(self,need,mood):
        """現在の機嫌値が必要機嫌値の条件を満たすか判定
        
        Args:
            need(int):必要機嫌値
            mood(int):現在の機嫌値
            Returns:
                bool:条件を満たす場合はTrue、満たさない場合はFalseを返す"""

        if(need ==0):
            return True
        elif(need>0):
            return (mood >= need)
        else:
            return (mood <= need)