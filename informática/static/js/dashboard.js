/* Gráfico de barras */

/* chart serve para envolver gráfico */
/* O <canvas> funciona como uma “tela em branco” para desenho gráfico via código. */

const ctx = document.getElementById('salesChart').getContext('2d');

new Chart(ctx, {
  type: 'bar',
  data: {
    labels: ['JAN', 'FEV', 'MAR', 'ABRIL', 'MAIO', 'JUN', 'JUL', 'AGOS', 'SET', 'OUT', 'NOV', 'DEZ'],
    datasets: [
      {
        label: '2024',
        data: [5, 8, 14, 10, 17, 14, 18, 22, 14, 11, 14, 18],
        backgroundColor: '#a49bcf'
      },
      {
        label: '2025',
        data: [6, 10, 18, 15, 19, 22, 25, 25, 18, 14, 14, 25],
        backgroundColor: '#4b3b8f'
      }
    ]
  },
  options: {
    responsive: true,
    plugins: {
      legend: {
        position: 'top'
      }
    },
    scales: {
      y: {
        beginAtZero: true
      }
    }
  }
});

/* Para os dois gráficos */

const Utils = {
  CHART_COLORS: {
    darkPurple: '#5a2197',
    mediumPurple: '#7531be',
    lightPurple: '#c48bff',
    intensePurple1: '#9546e9',
    intensePurple2: '#a05de7',
    intensePurple3: '#ac74e7'
  },
  transparentize: (color, opacity) => {
    const alpha = 1 - opacity;
    return color.replace('rgb', 'rgba').replace(')', `, ${alpha})`);
  }
};

/* Gráfico doughnut = rosquinha */

const doughnutData = {
  labels: ['Cor 1', 'Cor 2', 'Cor 3', 'Cor 4', 'Cor 5', 'Cor 6'],
  datasets: [{
    label: 'Distribuição',
    data: [15, 25, 10, 30, 12, 8], // DADOS FIXOS
    backgroundColor: Object.values(Utils.CHART_COLORS)
  }]
};

const doughnutConfig = {
  type: 'doughnut',
  data: doughnutData,
  options: {
    responsive: true,
    plugins: {
      legend: { position: 'top' },
      title: { display: true, text: 'Gráfico Doughnut' }
    }
  }
};

const ctx2 = document.getElementById('meuGraficoDoughnut');
new Chart(ctx2, doughnutConfig);

/* Gráfico de Linha */

const lineData = {
  labels: ['Dia 1', 'Dia 2', 'Dia 3', 'Dia 4', 'Dia 5', 'Dia 6'],
  datasets: [
    {
      label: 'Vendas por Dia',
      data: [20, 40, -10, 60, 30, -15], // DADOS FIXOS AQUI
      borderColor: Utils.CHART_COLORS.intensePurple2,
      backgroundColor: Utils.transparentize(Utils.CHART_COLORS.intensePurple2, 0.5),
      pointStyle: 'circle',
      pointRadius: 10,
      pointHoverRadius: 15,
      fill: false, // ABAIXO DA LINHA A AREA NAO É PREENCHIDA
      tension: 0.3
    }
  ]
};

const lineConfig = {
  type: 'line',
  data: lineData,
  options: {
    responsive: true,
    plugins: {
      title: {
        display: true,
        text: (ctx) => 'Gráfico de Linha: ' + ctx.chart.data.datasets[0].pointStyle,
      }
    }
  }
};

const ctx3 = document.getElementById('meuGraficoLinha');
new Chart(ctx3, lineConfig);