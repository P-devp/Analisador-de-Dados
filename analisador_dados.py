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
    
    # ===========================================
    # NOVA FUNÇÃO: LIMPEZA DE DADOS
    # ===========================================
    def clean_data(self):
        """Limpeza e tratamento dos dados"""
        if self.data is None:
            print("❌ Nenhum dado carregado!")
            return
        
        print("\n" + "="*60)
        print("🧹 LIMPEZA E TRATAMENTO DE DADOS")
        print("="*60)
        
        # 1. Remover duplicatas
        duplicatas_antes = len(self.data)
        self.data.drop_duplicates(inplace=True)
        duplicatas_depois = len(self.data)
        duplicatas_removidas = duplicatas_antes - duplicatas_depois
        
        if duplicatas_removidas > 0:
            print(f"✅ Duplicatas removidas: {duplicatas_removidas}")
        else:
            print(f"✅ Nenhuma duplicata encontrada")
        
        # 2. Tratar valores nulos
        print("\n🔍 Verificando valores nulos...")
        total_nulos = self.data.isnull().sum().sum()
        
        if total_nulos > 0:
            print(f"⚠️ Encontrados {total_nulos} valores nulos")
            
            for col in self.data.columns:
                qtd_nulos = self.data[col].isnull().sum()
                
                if qtd_nulos > 0:
                    # Para colunas numéricas, preencher com mediana
                    if self.data[col].dtype in ['int64', 'float64']:
                        mediana = self.data[col].median()
                        self.data[col].fillna(mediana, inplace=True)
                        print(f"   🔧 {col}: {qtd_nulos} nulos → preenchidos com mediana ({mediana:.2f})")
                    
                    # Para colunas de texto, preencher com 'Não informado'
                    else:
                        self.data[col].fillna('Não informado', inplace=True)
                        print(f"   🔧 {col}: {qtd_nulos} nulos → preenchidos com 'Não informado'")
        else:
            print("✅ Nenhum valor nulo encontrado!")
        
        # 3. Corrigir tipos de dados
        print("\n🔧 Corrigindo tipos de dados...")
        for col in self.data.columns:
            # Tentar converter colunas numéricas que estão como texto
            if self.data[col].dtype == 'object':
                try:
                    self.data[col] = pd.to_numeric(self.data[col])
                    print(f"   ✅ {col}: convertido para numérico")
                except:
                    pass
        
        # 4. Remover espaços extras em colunas de texto
        text_cols = self.data.select_dtypes(include=['object']).columns
        for col in text_cols:
            self.data[col] = self.data[col].str.strip()
        
        print("\n✅ Limpeza de dados concluída com sucesso!")
        print(f"📊 Dataset final: {self.data.shape[0]} linhas x {self.data.shape[1]} colunas")
    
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
        
        print("\n🔍 Últimas 5 linhas:")
        print(self.data.tail())
        
        print("\n📋 Informações do dataset:")
        print(self.data.info())
        
        print("\n📊 Estatísticas descritivas:")
        print(self.data.describe())
        
        print("\n❓ Valores nulos:")
        print(self.data.isnull().sum())
        
        print("\n📊 Tipos de dados:")
        print(self.data.dtypes)
        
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
            print(f"   • Soma total: {self.data[col].sum():.2f}")
    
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
            print(f"   • Categorias únicas: {self.data[col].nunique()}")
            print(f"   • Categoria mais comum: {self.data[col].mode()[0] if not self.data[col].mode().empty else 'N/A'}")
            print()
            
            value_counts = self.data[col].value_counts()
            for value, count in value_counts.head(10).items():
                percentage = (count / len(self.data)) * 100
                bar = "█" * int(percentage / 2)  # Barra de progresso simples
                print(f"   • {value:<20} {count:>5} ({percentage:>5.1f}%) {bar}")
    
    # ===========================================
    # NOVA FUNÇÃO: ANÁLISES AVANÇADAS
    # ===========================================
    def advanced_analysis(self):
        """Análises avançadas: correlações, outliers, tendências"""
        if self.data is None:
            print("❌ Nenhum dado carregado!")
            return
        
        print("\n" + "="*60)
        print("🚀 ANÁLISES AVANÇADAS")
        print("="*60)
        
        numeric_cols = self.data.select_dtypes(include=[np.number]).columns
        
        # 1. ANÁLISE DE CORRELAÇÕES
        if len(numeric_cols) > 1:
            print("\n📊 MATRIZ DE CORRELAÇÃO (Top correlações):")
            corr_matrix = self.data[numeric_cols].corr()
            
            correlacoes = []
            for i in range(len(corr_matrix.columns)):
                for j in range(i+1, len(corr_matrix.columns)):
                    corr = corr_matrix.iloc[i, j]
                    if abs(corr) > 0.3:  # Correlação significativa
                        correlacoes.append((corr_matrix.columns[i], 
                                          corr_matrix.columns[j], 
                                          corr))
            
            if correlacoes:
                # Ordenar por força da correlação
                correlacoes.sort(key=lambda x: abs(x[2]), reverse=True)
                
                for col1, col2, corr in correlacoes[:5]:  # Top 5
                    # Classificar a correlação
                    if abs(corr) > 0.7:
                        forca = "Forte"
                    elif abs(corr) > 0.5:
                        forca = "Moderada"
                    else:
                        forca = "Fraca"
                    
                    direcao = "Positiva" if corr > 0 else "Negativa"
                    print(f"   {col1} x {col2}: {corr:.3f} ({forca} - {direcao})")
            else:
                print("   Nenhuma correlação significativa encontrada")
        
        # 2. DETECÇÃO DE OUTLIERS
        print("\n⚠️ DETECÇÃO DE OUTLIERS (Método IQR):")
        outliers_encontrados = False
        
        for col in numeric_cols:
            Q1 = self.data[col].quantile(0.25)
            Q3 = self.data[col].quantile(0.75)
            IQR = Q3 - Q1
            limite_inferior = Q1 - 1.5 * IQR
            limite_superior = Q3 + 1.5 * IQR
            
            outliers = self.data[(self.data[col] < limite_inferior) | 
                               (self.data[col] > limite_superior)]
            
            if len(outliers) > 0:
                outliers_encontrados = True
                pct_outliers = (len(outliers) / len(self.data)) * 100
                print(f"   • {col}: {len(outliers)} outliers ({pct_outliers:.1f}%)")
                print(f"     Limites: [{limite_inferior:.2f} - {limite_superior:.2f}]")
        
        if not outliers_encontrados:
            print("   ✅ Nenhum outlier significativo detectado")
        
        # 3. ANÁLISE TEMPORAL (se existir coluna de data)
        date_cols = self.data.select_dtypes(include=['datetime64']).columns
        if len(date_cols) > 0 and len(numeric_cols) > 0:
            print(f"\n📈 ANÁLISE TEMPORAL:")
            
            # Criar cópia para não modificar original
            df_temp = self.data.copy()
            df_temp.set_index(date_cols[0], inplace=True)
            
            # Agrupar por mês
            coluna_analise = numeric_cols[0]
            try:
                monthly = df_temp[coluna_analise].resample('M').agg(['sum', 'mean', 'count'])
                
                print(f"   📊 Resumo mensal de '{coluna_analise}':")
                print(monthly.tail())
                
                # Calcular crescimento
                if len(monthly) > 1:
                    crescimento = monthly['sum'].pct_change().mean() * 100
                    print(f"\n   📈 Crescimento médio mensal: {crescimento:.2f}%")
                    
                    # Melhor e pior mês
                    melhor_mes = monthly['sum'].idxmax()
                    pior_mes = monthly['sum'].idxmin()
                    print(f"   📈 Melhor mês: {melhor_mes.strftime('%B/%Y')} - R$ {monthly['sum'].max():.2f}")
                    print(f"   📉 Pior mês: {pior_mes.strftime('%B/%Y')} - R$ {monthly['sum'].min():.2f}")
            except:
                print("   ⚠️ Não foi possível realizar análise temporal")
        
        # 4. RESUMO EXECUTIVO
        print("\n" + "="*60)
        print("📋 RESUMO EXECUTIVO")
        print("="*60)
        print(f"✅ Dataset analisado: {self.data.shape[0]} registros")
        print(f"✅ Variáveis numéricas: {len(numeric_cols)}")
        print(f"✅ Dados completos: {(1 - self.data.isnull().sum().sum()/len(self.data))*100:.1f}%")
        
        # Recomendações automáticas
        print("\n💡 INSIGHTS AUTOMÁTICOS:")
        if len(numeric_cols) > 1:
            # Verificar se há correlações fortes
            if correlacoes and any(abs(c[2]) > 0.7 for c in correlacoes):
                print("   • Existem correlações fortes entre variáveis - considere análise multivariada")
            if outliers_encontrados:
                print("   • Foram encontrados outliers - verifique se são erros ou casos especiais")
            print("   • Considere criar dashboard para monitoramento contínuo")
    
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
            
            # Top categorias
            categorical_cols = self.data.select_dtypes(include=['object']).columns
            if len(categorical_cols) > 0:
                f.write(f"\n\n📋 Top 5 - {categorical_cols[0]}:\n")
                f.write(self.data[categorical_cols[0]].value_counts().head().to_string())
        
        print(f"✅ Relatório exportado para: {report_file}")


def main():
    """Função principal do analisador de dados"""
    
    print("="*60)
    print("📊 ANALISADOR DE DADOS EM PYTHON - VERSÃO PROFISSIONAL")
    print("="*60)
    print("🚀 Com limpeza de dados, análises avançadas e detecção de outliers")
    print("="*60)
    
    analyzer = DataAnalyzer()
    
    while True:
        print("\n" + "="*60)
        print("📋 MENU PRINCIPAL")
        print("="*60)
        print("1. 📁 Carregar arquivo de dados")
        print("2. 🎲 Usar dados de exemplo")
        print("3. 🧹 Limpeza e tratamento de dados")      # NOVO
        print("4. 📊 Informações básicas")
        print("5. 📈 Análise numérica")
        print("6. 📋 Análise categórica")
        print("7. 🚀 Análises avançadas")                 # NOVO
        print("8. 📊 Criar visualizações")
        print("9. 💾 Exportar análise")
        print("10. 🚪 Sair")
        print("="*60)
        
        option = input("\n🔢 Escolha uma opção (1-10): ").strip()
        
        if option == '1':
            file_path = input("📁 Digite o caminho do arquivo: ").strip()
            if file_path:
                analyzer.load_data(file_path)
        
        elif option == '2':
            analyzer.create_sample_data()
        
        elif option == '3':
            analyzer.clean_data()
        
        elif option == '4':
            analyzer.show_basic_info()
        
        elif option == '5':
            analyzer.analyze_numeric_data()
        
        elif option == '6':
            analyzer.analyze_categorical_data()
        
        elif option == '7':
            analyzer.advanced_analysis()
        
        elif option == '8':
            analyzer.create_visualizations()
        
        elif option == '9':
            analyzer.export_analysis()
        
        elif option == '10':
            print("\n👋 Obrigado por usar o Analisador de Dados!")
            print("⭐ Não esqueça de dar uma estrela no GitHub!")
            break
        
        else:
            print("❌ Opção inválida! Tente novamente.")

if __name__ == "__main__":
    main()