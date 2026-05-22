import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import os
import sys

class DataAnalyzer:
    def __init__(self):
        """Inicializa o analisador de dados"""
        self.data = None
        self.file_path = None
        
    def load_data(self, file_path):
        """
        Carrega dados de diferentes formatos de arquivo
        Suporta: CSV, Excel, JSON, TXT
        """
        try:
            self.file_path = file_path
            file_extension = file_path.split('.')[-1].lower()
            
            if file_extension == 'csv':
                self.data = pd.read_csv(file_path)
            elif file_extension in ['xlsx', 'xls']:
                self.data = pd.read_excel(file_path)
            elif file_extension == 'json':
                self.data = pd.read_json(file_path)
            elif file_extension == 'txt':
                self.data = pd.read_csv(file_path, sep='\t')
            else:
                print(f"Formato de arquivo não suportado: {file_extension}")
                return False
                
            print(f"✅ Dados carregados com sucesso!")
            print(f"📊 Dimensões: {self.data.shape[0]} linhas x {self.data.shape[1]} colunas")
            return True
            
        except Exception as e:
            print(f"❌ Erro ao carregar arquivo: {e}")
            return False
    
    def create_sample_data(self):
        """Cria dados de exemplo para demonstração"""
        np.random.seed(42)
        
        # Criar dados de vendas
        data = {
            'Data': pd.date_range(start='2024-01-01', periods=100, freq='D'),
            'Vendedor': np.random.choice(['Ana', 'Carlos', 'Maria', 'João', 'Pedro'], 100),
            'Produto': np.random.choice(['Notebook', 'Smartphone', 'Tablet', 'Monitor', 'Teclado'], 100),
            'Categoria': np.random.choice(['Eletrônicos', 'Acessórios', 'Computadores'], 100),
            'Quantidade': np.random.randint(1, 50, 100),
            'Preço_Unitário': np.random.uniform(100, 5000, 100),
            'Cidade': np.random.choice(['São Paulo', 'Rio de Janeiro', 'Belo Horizonte', 'Brasília', 'Curitiba'], 100)
        }
        
        self.data = pd.DataFrame(data)
        self.data['Total_Venda'] = self.data['Quantidade'] * self.data['Preço_Unitário']
        print("✅ Dados de exemplo criados com sucesso!")
        return True
    
    def show_basic_info(self):
        """Mostra informações básicas do dataset"""
        if self.data is None:
            print("❌ Nenhum dado carregado!")
            return
        
        print("\n" + "="*60)
        print("📊 INFORMAÇÕES BÁSICAS DO DATASET")
        print("="*60)
        
        print("\n🔍 Primeiras 5 linhas:")
        print(self.data.head())
        
        print("\n📋 Informações do dataset:")
        print(self.data.info())
        
        print("\n📊 Estatísticas descritivas:")
        print(self.data.describe())
        
        print("\n❓ Valores nulos:")
        print(self.data.isnull().sum())
        
    def analyze_numeric_data(self):
        """Analisa dados numéricos"""
        if self.data is None:
            print("❌ Nenhum dado carregado!")
            return
        
        print("\n" + "="*60)
        print("📈 ANÁLISE DE DADOS NUMÉRICOS")
        print("="*60)
        
        numeric_cols = self.data.select_dtypes(include=[np.number]).columns
        
        if len(numeric_cols) == 0:
            print("⚠️ Nenhuma coluna numérica encontrada!")
            return
        
        print(f"\n📊 Colunas numéricas encontradas: {len(numeric_cols)}")
        
        for col in numeric_cols:
            print(f"\n📈 Análise da coluna '{col}':")
            print(f"   • Média: {self.data[col].mean():.2f}")
            print(f"   • Mediana: {self.data[col].median():.2f}")
            print(f"   • Desvio padrão: {self.data[col].std():.2f}")
            print(f"   • Mínimo: {self.data[col].min():.2f}")
            print(f"   • Máximo: {self.data[col].max():.2f}")
            print(f"   • Quartil 25%: {self.data[col].quantile(0.25):.2f}")
            print(f"   • Quartil 75%: {self.data[col].quantile(0.75):.2f}")
    
    def analyze_categorical_data(self):
        """Analisa dados categóricos"""
        if self.data is None:
            print("❌ Nenhum dado carregado!")
            return
        
        print("\n" + "="*60)
        print("📊 ANÁLISE DE DADOS CATEGÓRICOS")
        print("="*60)
        
        categorical_cols = self.data.select_dtypes(include=['object', 'category']).columns
        
        if len(categorical_cols) == 0:
            print("⚠️ Nenhuma coluna categórica encontrada!")
            return
        
        print(f"\n📊 Colunas categóricas encontradas: {len(categorical_cols)}")
        
        for col in categorical_cols:
            print(f"\n📋 Frequência da coluna '{col}':")
            value_counts = self.data[col].value_counts()
            for value, count in value_counts.head(10).items():
                percentage = (count / len(self.data)) * 100
                print(f"   • {value}: {count} ({percentage:.1f}%)")
    
    def create_visualizations(self):
        """Cria visualizações dos dados"""
        if self.data is None:
            print("❌ Nenhum dado carregado!")
            return
        
        print("\n" + "="*60)
        print("📈 CRIANDO VISUALIZAÇÕES")
        print("="*60)
        
        # Criar diretório para gráficos se não existir
        if not os.path.exists('graficos'):
            os.makedirs('graficos')
        
        # Configurar estilo dos gráficos
        plt.style.use('seaborn-v0_8-darkgrid')
        
        # 1. Histograma para colunas numéricas
        numeric_cols = self.data.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 0:
            fig, axes = plt.subplots(min(len(numeric_cols), 3), 1, figsize=(10, 12))
            if len(numeric_cols) == 1:
                axes = [axes]
            
            for i, col in enumerate(numeric_cols[:3]):
                axes[i].hist(self.data[col].dropna(), bins=20, alpha=0.7, color='skyblue', edgecolor='black')
                axes[i].set_title(f'Distribuição de {col}')
                axes[i].set_xlabel(col)
                axes[i].set_ylabel('Frequência')
            
            plt.tight_layout()
            plt.savefig('graficos/histogramas.png', dpi=100, bbox_inches='tight')
            print("✅ Histogramas salvos em 'graficos/histogramas.png'")
            plt.close()
        
        # 2. Boxplot
        if len(numeric_cols) > 0:
            fig, ax = plt.subplots(figsize=(10, 6))
            self.data[numeric_cols].boxplot(ax=ax)
            ax.set_title('Boxplot das Variáveis Numéricas')
            ax.set_ylabel('Valores')
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.savefig('graficos/boxplot.png', dpi=100, bbox_inches='tight')
            print("✅ Boxplot salvo em 'graficos/boxplot.png'")
            plt.close()
        
        # 3. Matriz de correlação
        if len(numeric_cols) > 1:
            fig, ax = plt.subplots(figsize=(10, 8))
            correlation_matrix = self.data[numeric_cols].corr()
            sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0, ax=ax)
            ax.set_title('Matriz de Correlação')
            plt.tight_layout()
            plt.savefig('graficos/correlacao.png', dpi=100, bbox_inches='tight')
            print("✅ Matriz de correlação salva em 'graficos/correlacao.png'")
            plt.close()
        
        # 4. Gráfico de barras para dados categóricos
        categorical_cols = self.data.select_dtypes(include=['object', 'category']).columns
        if len(categorical_cols) > 0:
            fig, axes = plt.subplots(min(len(categorical_cols), 2), 1, figsize=(10, 10))
            if len(categorical_cols) == 1:
                axes = [axes]
            
            for i, col in enumerate(categorical_cols[:2]):
                value_counts = self.data[col].value_counts().head(10)
                axes[i].bar(range(len(value_counts)), value_counts.values, color='lightcoral')
                axes[i].set_title(f'Top 10 - {col}')
                axes[i].set_xlabel(col)
                axes[i].set_ylabel('Contagem')
                axes[i].set_xticks(range(len(value_counts)))
                axes[i].set_xticklabels(value_counts.index, rotation=45)
            
            plt.tight_layout()
            plt.savefig('graficos/categoricos.png', dpi=100, bbox_inches='tight')
            print("✅ Gráficos categóricos salvos em 'graficos/categoricos.png'")
            plt.close()
    
    def export_analysis(self):
        """Exporta a análise para arquivo"""
        if self.data is None:
            print("❌ Nenhum dado carregado!")
            return
        
        print("\n" + "="*60)
        print("💾 EXPORTANDO ANÁLISE")
        print("="*60)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Criar diretório para relatórios
        if not os.path.exists('relatorios'):
            os.makedirs('relatorios')
        
        # Salvar dados em CSV
        output_file = f'relatorios/analise_{timestamp}.csv'
        self.data.to_csv(output_file, index=False)
        print(f"✅ Dados exportados para: {output_file}")
        
        # Criar relatório resumido
        report_file = f'relatorios/relatorio_{timestamp}.txt'
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write("="*60 + "\n")
            f.write("RELATÓRIO DE ANÁLISE DE DADOS\n")
            f.write(f"Data: {datetime.now().strftime('%d/%m/%Y %H:%M')}\n")
            f.write("="*60 + "\n\n")
            
            f.write(f"Dimensões do dataset: {self.data.shape[0]} linhas x {self.data.shape[1]} colunas\n\n")
            
            f.write("Colunas:\n")
            for col in self.data.columns:
                f.write(f"  • {col} ({self.data[col].dtype})\n")
            
            # Estatísticas numéricas
            numeric_cols = self.data.select_dtypes(include=[np.number]).columns
            if len(numeric_cols) > 0:
                f.write("\n📊 Estatísticas Numéricas:\n")
                f.write(self.data[numeric_cols].describe().to_string())
            
            # Valores nulos
            f.write("\n\n❓ Valores Nulos:\n")
            f.write(self.data.isnull().sum().to_string())
        
        print(f"✅ Relatório exportado para: {report_file}")

def main():
    """Função principal do analisador de dados"""
    
    print("="*60)
    print("📊 ANALISADOR DE DADOS EM PYTHON")
    print("="*60)
    
    analyzer = DataAnalyzer()
    
    while True:
        print("\n" + "="*60)
        print("📋 MENU PRINCIPAL")
        print("="*60)
        print("1. 📁 Carregar arquivo de dados")
        print("2. 🎲 Usar dados de exemplo")
        print("3. 📊 Informações básicas")
        print("4. 📈 Análise numérica")
        print("5. 📋 Análise categórica")
        print("6. 📊 Criar visualizações")
        print("7. 💾 Exportar análise")
        print("8. 🚪 Sair")
        print("="*60)
        
        option = input("\n🔢 Escolha uma opção (1-8): ").strip()
        
        if option == '1':
            file_path = input("📁 Digite o caminho do arquivo: ").strip()
            if file_path:
                analyzer.load_data(file_path)
        
        elif option == '2':
            analyzer.create_sample_data()
        
        elif option == '3':
            analyzer.show_basic_info()
        
        elif option == '4':
            analyzer.analyze_numeric_data()
        
        elif option == '5':
            analyzer.analyze_categorical_data()
        
        elif option == '6':
            analyzer.create_visualizations()
        
        elif option == '7':
            analyzer.export_analysis()
        
        elif option == '8':
            print("\n👋 Obrigado por usar o Analisador de Dados!")
            break
        
        else:
            print("❌ Opção inválida! Tente novamente.")

if __name__ == "__main__":
    main()