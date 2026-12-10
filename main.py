from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.image import Image
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup
from kivy.metrics import dp
from kivy.graphics import Color, RoundedRectangle, Line
import glob, os, webbrowser
from urllib.parse import quote

NUMERO_DIRECAO = "244935673393"

Window.clearcolor = (0.02, 0.02, 0.02, 1)
DOURADO = (0.92, 0.72, 0.20, 1)
BRANCO = (1, 1, 1, 1)

def kz(n):
    return f"{n:,}".replace(",", ".") + " Kz"

def caixinha(texto):
    campo = TextInput(hint_text=texto, font_size=dp(18), multiline=False,
                      background_normal="", background_active="",
                      background_color=(0, 0, 0, 0),
                      foreground_color=BRANCO, hint_text_color=(0.55, 0.55, 0.58, 1),
                      cursor_color=DOURADO,
                      padding=[dp(16), dp(15), dp(16), dp(15)],
                      size_hint_y=None, height=dp(56))
    def desenhar(w, v):
        w.canvas.before.clear()
        with w.canvas.before:
            Color(0.10, 0.10, 0.11, 1)
            RoundedRectangle(pos=w.pos, size=w.size, radius=[dp(16)])
            Color(*DOURADO)
            Line(rounded_rectangle=(w.x, w.y, w.width, w.height, dp(16)),
                 width=dp(1.2) if w.focus else dp(0.6))
    campo.bind(pos=desenhar, size=desenhar, focus=desenhar)
    return campo

class BotaoRedondo(Button):
    def __init__(self, texto, cheio=False, **kw):
        super().__init__(text=texto, font_size=dp(26), bold=True, **kw)
        self.cheio = cheio
        self.background_normal = ""
        self.background_color = (0, 0, 0, 0)
        self.color = (0, 0, 0, 1) if cheio else DOURADO
        self.bind(pos=self.desenhar, size=self.desenhar, state=self.desenhar)
    def desenhar(self, *a):
        self.canvas.before.clear()
        with self.canvas.before:
            if self.cheio:
                Color(0.95, 0.80, 0.42, 1)
            else:
                Color(0.22, 0.22, 0.24, 1) if self.state == "down" else Color(0.16, 0.16, 0.18, 1)
            RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(14)])

class BotaoVerde(Button):
    def __init__(self, **kw):
        super().__init__(text="Enviar no WhatsApp", font_size=dp(21), bold=True, **kw)
        self.background_normal = ""
        self.background_color = (0, 0, 0, 0)
        self.color = (1, 1, 1, 1)
        self.bind(pos=self.desenhar, size=self.desenhar, state=self.desenhar)
    def desenhar(self, *a):
        self.canvas.before.clear()
        with self.canvas.before:
            Color(0.05, 0.55, 0.22, 1) if self.state == "down" else Color(0.07, 0.65, 0.25, 1)
            RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(18)])

class BotaoSeta(Button):
    def __init__(self, **kw):
        super().__init__(font_size=dp(20), bold=True, **kw)
        self.background_normal = ""
        self.background_color = (0, 0, 0, 0)
        self.color = DOURADO
        self.bind(pos=self.desenhar, size=self.desenhar, state=self.desenhar)
    def desenhar(self, *a):
        self.canvas.before.clear()
        with self.canvas.before:
            Color(0.20, 0.17, 0.08, 1) if self.state == "down" else Color(0.12, 0.11, 0.08, 1)
            RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(16)])
            Color(*DOURADO)
            Line(rounded_rectangle=(self.x, self.y, self.width, self.height, dp(16)),
                 width=dp(1.2))

class Cartao(BoxLayout):
    def __init__(self, nome, preco, app, **kw):
        super().__init__(orientation="vertical", padding=dp(10), spacing=dp(6), **kw)
        self.nome = nome.replace("\n", " ")
        self.preco, self.app = preco, app
        self.bind(pos=self.desenhar, size=self.desenhar)
        titulo = Label(text=f"[b]{nome}[/b]", markup=True, font_size=dp(20),
                       color=BRANCO, halign="center", valign="middle",
                       size_hint_y=None, height=dp(52))
        titulo.bind(size=titulo.setter("text_size"))
        self.add_widget(titulo)
        self.add_widget(Label(text=kz(preco), font_size=dp(20), bold=True,
                              color=DOURADO, halign="center",
                              size_hint_y=None, height=dp(28)))
        controles = BoxLayout(spacing=dp(8), size_hint_y=None, height=dp(50))
        menos = BotaoRedondo("-")
        menos.bind(on_press=lambda b: self.mudar(-1))
        self.qtd = TextInput(text="0", font_size=dp(22), halign="center",
                             multiline=False, input_filter="int", input_type="number",
                             background_normal="", background_active="",
                             background_color=(0.05, 0.05, 0.06, 1),
                             foreground_color=BRANCO, cursor_color=DOURADO,
                             padding=[dp(4), dp(12), dp(4), dp(4)])
        self.qtd.bind(on_text_validate=lambda i: self.app.recalcular())
        self.qtd.bind(focus=lambda i, f: self.app.recalcular() if not f else None)
        mais = BotaoRedondo("+", cheio=True)
        mais.bind(on_press=lambda b: self.mudar(1))
        controles.add_widget(menos)
        controles.add_widget(self.qtd)
        controles.add_widget(mais)
        self.add_widget(controles)

    def quantidade(self):
        try:
            return max(0, int(self.qtd.text or 0))
        except:
            return 0

    def mudar(self, valor):
        self.qtd.text = str(max(0, self.quantidade() + valor))
        self.app.recalcular()

    def desenhar(self, *a):
        self.canvas.before.clear()
        with self.canvas.before:
            Color(0.10, 0.10, 0.11, 1)
            RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(20)])
            Color(*DOURADO)
            Line(rounded_rectangle=(self.x + dp(20), self.top - dp(13),
                                    self.width - dp(40), dp(4), dp(2)), width=dp(1.6))

class MeuApp(App):
    def build(self):
        self.cartoes = []
        self.aberto = False
        raiz = BoxLayout(orientation="vertical", padding=dp(16), spacing=dp(10))

        fotos = sorted(glob.glob("/sdcard/Download/logo*"), key=os.path.getmtime)
        if os.path.exists("logo.png"):
            fotos = ["logo.png"]
        if fotos:
            raiz.add_widget(Image(source=fotos[-1], size_hint_y=None, height=dp(105),
                                  allow_stretch=True, keep_ratio=True))
        raiz.add_widget(Label(text="—  Servicos Escolares  —", font_size=dp(18),
                              bold=True, color=DOURADO, size_hint_y=None, height=dp(28)))

        grade = GridLayout(cols=2, spacing=dp(14), size_hint_y=None)
        grade.bind(minimum_height=grade.setter("height"))
        servicos = [("Folha", 150), ("Boletim", 1000), ("Uniforme", 25000),
                    ("Uni. Ed.\nFisica", 25000), ("Bola", 2000),
                    ("Miss/Mister", 1000), ("Interclasse\nFutebol", 8000)]
        for nome, preco in servicos:
            c = Cartao(nome, preco, self, size_hint_y=None, height=dp(168))
            self.cartoes.append(c)
            grade.add_widget(c)

        rolagem = ScrollView()
        rolagem.add_widget(grade)
        raiz.add_widget(rolagem)

        self.seta = BotaoSeta(text="^  Dados do aluno  ^",
                              size_hint_y=None, height=dp(60))
        self.seta.bind(on_release=self.alternar)
        raiz.add_widget(self.seta)

        self.area_painel = BoxLayout(orientation="vertical",
                                     size_hint_y=None, height=0)
        raiz.add_widget(self.area_painel)

        self.painel = BoxLayout(orientation="vertical", spacing=dp(12),
                                size_hint_y=None, height=dp(124))
        self.nome = caixinha("Nome do aluno")
        self.painel.add_widget(self.nome)
        linha = BoxLayout(spacing=dp(12), size_hint_y=None, height=dp(56))
        self.classe = caixinha("Classe (ex: 8a)")
        self.sala = caixinha("Sala (ex: 3)")
        linha.add_widget(self.classe)
        linha.add_widget(self.sala)
        self.painel.add_widget(linha)

        rodape = BoxLayout(spacing=dp(10), size_hint_y=None, height=dp(70),
                           padding=[dp(16), dp(10), dp(10), dp(10)])
        with rodape.canvas.before:
            Color(0.10, 0.10, 0.11, 1)
            self.barra = RoundedRectangle(radius=[dp(20)])
            Color(*DOURADO)
            self.borda = Line(width=dp(1.4))
        def ajustar(w, v):
            self.barra.pos, self.barra.size = w.pos, w.size
            self.borda.rounded_rectangle = (w.x, w.y, w.width, w.height, dp(20))
        rodape.bind(pos=ajustar, size=ajustar)

        self.total_label = Label(text="Total: 0 Kz", font_size=dp(23), bold=True,
                                 color=BRANCO, halign="left", valign="middle")
        self.total_label.bind(size=self.total_label.setter("text_size"))
        rodape.add_widget(self.total_label)
        limpar = Button(text="Limpar", font_size=dp(17), bold=True, color=DOURADO,
                        background_normal="", background_color=(0.16, 0.16, 0.18, 1),
                        size_hint_x=0.32)
        limpar.bind(on_press=self.limpar)
        rodape.add_widget(limpar)
        raiz.add_widget(rodape)

        enviar = BotaoVerde(size_hint_y=None, height=dp(62))
        enviar.bind(on_press=self.enviar)
        raiz.add_widget(enviar)
        return raiz

    def alternar(self, btn):
        self.aberto = not self.aberto
        if self.aberto:
            self.area_painel.height = dp(124)
            self.area_painel.add_widget(self.painel)
            self.seta.text = "v  Dados do aluno  v"
        else:
            self.nome.focus = self.classe.focus = self.sala.focus = False
            self.area_painel.clear_widgets()
            self.area_painel.height = 0
            nome = self.nome.text.strip()
            self.seta.text = f"^  {nome}  ^" if nome else "^  Dados do aluno  ^"

    def recalcular(self):
        total = sum(c.quantidade() * c.preco for c in self.cartoes)
        self.total_label.text = "Total: " + kz(total)
        return total

    def limpar(self, btn):
        for c in self.cartoes:
            c.qtd.text = "0"
        self.recalcular()

    def aviso(self, texto):
        Popup(title="Atencao", content=Label(text=texto, halign="center"),
              size_hint=(0.85, 0.3)).open()

    def enviar(self, btn):
        if not self.nome.text.strip():
            if not self.aberto:
                self.alternar(btn)
            self.aviso("Toca na seta e escreve\nprimeiro o nome do aluno")
            return
        if self.recalcular() == 0:
            self.aviso("Escolhe pelo menos\num item com o +")
            return
        linhas = ["*JOS-CHRIS - Pedido*",
                  f"Aluno: {self.nome.text.strip()}",
                  f"Classe: {self.classe.text.strip() or '-'} | Sala: {self.sala.text.strip() or '-'}",
                  ""]
        for c in self.cartoes:
            q = c.quantidade()
            if q > 0:
                linhas.append(f"{c.nome} x{q} = {kz(q * c.preco)}")
        linhas.append("")
        linhas.append(f"*Total: {kz(self.recalcular())}*")
        texto = quote("\n".join(linhas))
        url = f"whatsapp://send?phone={NUMERO_DIRECAO}&text={texto}"
        try:
            from jnius import autoclass
            Intent = autoclass("android.content.Intent")
            Uri = autoclass("android.net.Uri")
            PythonActivity = autoclass("org.kivy.android.PythonActivity")
            intent = Intent(Intent.ACTION_VIEW, Uri.parse(url))
            intent.setPackage("com.whatsapp")
            PythonActivity.mActivity.startActivity(intent)
        except Exception:
            webbrowser.open(url)

MeuApp().run()
