from PyQt5 import QtWidgets
from PyQt5 import QtGui
import qt_pitynaui
import pityna

class MainWindow(QtWidgets.QMainWindow):
    """
    QtWidgers.QMainWindowを継承したサブクラス 
    UI画面構築行う
    
    Attribute:
        pityna(obj):Pitynaクラスのオブジェクト
        action(bool):ラジオボタンの状態保持
        ui(obj):Ui_MainWindowオブジェクト保持   
    """
    def hidden_responder_name(self):
        """RadioButton_2がオンの時に呼ばれるイベントハンドラー"""
        self.action = False

    def __init__(self):
        super().__init__()
        self.pityna = pityna.Pityna('pityna')
        self.action = True
        self.ui = qt_pitynaui.Ui_MainWindow()
        self.ui.setupUi(self)

    def putlog(self, str):
        """
        ログ用のリストにテキストを追加するメソッド
        """
        self.ui.listWidget.addItem(str)
        """
        AttributeError: 'Ui_MainWindow' object has no attribute 'ListWidgetLog'. Did you mean: 'listWidget'?
        """

    def prompt(self):
        """
        ピティナのプロンプト
        """
        p=self.pityna.get_name()
        """
        AttributeError: 'Pityna' object has no attribute 'det_name'. Did you mean: 'get_name'?
        def ✖
        get 〇
        """
        if self.action == True:
            p +=':' + self.pityna.get_responder_name()
        return p + '>'

    def change_looks(self):
        """
        機嫌値で見た目の変更
        """
        #Emotionクラスのmoodを取得
        em=self.pityna.emotion.mood

        #デフォルトの表情
        if -5 <= em <= 5:
            self.ui.LabelShowImg.setPixmap(QtGui.QPixmap(':/re/img//talk.png'))
        #不機嫌な表情
        elif -10<= em < -5:
            self.ui.LabelShowImg.setPixmap(QtGui.QPixmap(':/re/img/empty.png'))
        #怒りの表情
        elif -15<= em < -10:
            self.ui.LabelShowImg.setPixmap(QtGui.QPixmap(':/re/img/angry.png'))
        #嬉しさの表情
        elif 5 < em <= 10:
            self.ui.LabelShowImg.setPixmap(QtGui.QPixmap(':/re/img/happy.png'))


    def button_talk_slot(self):
        """
        トークボタンのイベントハンドラー
        """
        value = self.ui.lineEdit.text()

        if not value:
            #未入力の場合の表示
            self.ui.LabelResponce.setText('何か入力してください')
            """AttributeError:存在しない属性にアクセスしようとした場合に発生するエラー（LabelReaponce）"""
        else:
            #発言があれば対話オブジェクトを実行
            #応答メッセージを出力
            response = self.pityna.dialogue(value)
            #プロンプト記号にユーザーの発言を連結してログ用のリストに出力
            self.ui.LabelResponce.setText(response)
            #ピティナのプロンプト記号に応答メッセージを連結してログ用のリストに出力
            self.putlog('>'+value)
            self.putlog(self.prompt() + response)
            self.ui.lineEdit.clear()
            """AttributeError:putlogがなかった"""

        #ピティナのイメージを現在の機嫌値に合わせる
        self.change_looks()

    def closeEvent(self, event):
        """
        ウィンドウを閉じるcloseメソッド実行時にQCloseEventによって呼ばれる

        Overrides:
            ・メッセージボックスを表示
            ・[yes]が押された場合はイベント続行してウィジェットを閉じる
            ・[no]が押された場合はイベントを中止してウィジェットを閉じない

        Args:
            event(obj):閉じるイベント発生時に渡されるQCloseEventオブジェクト
        """
        reply = QtWidgets.QMessageBox.question(self, '確認', '終了してもよろしいですか？',
                                               buttons = QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No)
        #yesが押された場合はイベントを続行してウィジェットを閉じるnoクリックで閉じる処理を無効か
        if reply == QtWidgets.QMessageBox.Yes:
            event.accept()
        else:
            event.ignore()

    def show_responder_name(self):
        """
        RadioButton_1がオンと時に呼ばれるイベントハンドラー
        """
        #ラジオボタンの状態を保持する変数(action)をTrueに設定
        self.action = True

    def hide_responder_name(self):
        """
        RadioButton_2がオンと時に呼ばれるイベントハンドラー
        """
        #ラジオボタンの状態を保持する変数(action)をFalseに設定
        self.action = False

            
        
       
