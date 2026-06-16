<template>
  <div ref="chartRef" class="wordcloud-chart"></div>
</template>

<script>
import echarts from 'echarts'
import 'echarts-wordcloud'

export default {
  data() {
    return {
      chart: null,
      resizeTimer: null,
      // 兜底数据：保证即使父组件没传数据也能显示
      mockData: [
        { name: '比亚迪 秦PLUS', value: 236129 },
        { name: '大众 朗逸', value: 144792 },
        { name: '丰田 卡罗拉', value: 132140 },
        { name: '吉利 银河', value: 90530 },
        { name: '特斯拉 Model Y', value: 87620 },
        { name: '五菱 海鸥', value: 82410 },
        { name: '本田 CR-V', value: 76350 },
        { name: '小鹏 P7', value: 68240 },
        { name: '宝马 3系', value: 59430 },
        { name: '奔驰 C级', value: 54280 },
        { name: '奥迪 A4L', value: 48760 },
        { name: '理想 L6', value: 45320 },
        { name: '蔚来 ES6', value: 38920 },
        { name: '问界 M7', value: 35680 },
        { name: '小米 SU7', value: 32450 },
        { name: '长安 CS75', value: 28960 },
        { name: '哈弗 H6', value: 26340 },
        { name: '奇瑞 瑞虎8', value: 24180 },
        { name: '日产 轩逸', value: 22350 },
        { name: '本田 雅阁', value: 19870 },
        { name: '现代 伊兰特', value: 18540 },
        { name: '起亚 K3', value: 16720 },
        { name: '福特 福克斯', value: 15280 },
        { name: '雪佛兰 科鲁兹', value: 13840 },
        { name: '凯迪拉克 CT5', value: 12450 },
        { name: '沃尔沃 XC60', value: 11280 },
        { name: '雷克萨斯 ES', value: 10560 },
        { name: '英菲尼迪 Q50L', value: 9870 },
        { name: '讴歌 RDX', value: 8650 },
        { name: '马自达 3昂克赛拉', value: 7890 }
      ]
    }
  },
  props: {
    cdata: {
      type: Array,
      default: () => []
    }
  },
  watch: {
    cdata: {
      handler(newData) {
        console.log('wordcloud cdata changed:', newData ? newData.length : 0)
        if (this.chart) {
          this.updateChart(newData)
        }
      },
      immediate: false,
      deep: true
    }
  },
  mounted() {
    this.$nextTick(() => {
      this.$nextTick(() => {
        this.initChart()
      })
    })
    window.addEventListener('resize', this.resizeChart)
  },
  beforeDestroy() {
    window.removeEventListener('resize', this.resizeChart)
    if (this.resizeTimer) clearTimeout(this.resizeTimer)
    if (this.chart) {
      this.chart.dispose()
      this.chart = null
    }
  },
  methods: {
    initChart() {
      try {
        if (!this.$refs.chartRef) {
          console.error('chartRef is not ready')
          return
        }
        const ref = this.$refs.chartRef
        const width = ref.clientWidth
        const height = ref.clientHeight
        console.log('init wordcloud chart, size:', width, 'x', height, 'cdata:', this.cdata ? this.cdata.length : 0)
        
        this.chart = echarts.init(ref)
        // 立即使用现有数据或 mock 数据初始化
        const data = (this.cdata && this.cdata.length > 0) ? this.cdata : this.mockData
        this.updateChart(data)
      } catch (error) {
        console.error('ECharts init error:', error)
      }
    },
    resizeChart() {
      if (this.resizeTimer) clearTimeout(this.resizeTimer)
      this.resizeTimer = setTimeout(() => {
        if (this.chart) {
          this.chart.resize()
        }
      }, 200)
    },
    updateChart(data) {
      if (!this.chart) return
      if (!data || data.length === 0) return
      
      // 16色调色板
      const colorList = [
        '#37a2da', '#32c5e9', '#9fe6b8', '#ffdb5c', '#ff9f7f',
        '#fb7293', '#e7bcf3', '#8378ea', '#46c9aa', '#ff6b6b',
        '#feca57', '#5f27cd', '#00d2d3', '#ff9ff3', '#54a0ff', '#5f9ee3'
      ]
      
      // 数据归一化（仅用于字号显示，不影响 tooltip 显示的真实销量）
      const values = data.map(d => d.value || 0).filter(v => v > 0)
      if (values.length === 0) return
      const maxVal = Math.max(...values)
      const minVal = Math.min(...values)
      
      // 限制数据量，并保存原始销量用于 tooltip
      const limitedData = data.slice(0, 60).map(item => {
        let v = item.value || 0
        // 归一化：把销量映射到 10-100 的范围（仅用于字号）
        let normalizedValue = 10
        if (maxVal > minVal) {
          normalizedValue = 10 + ((v - minVal) / (maxVal - minVal)) * 90
        }
        return {
          name: item.name,
          value: Math.round(normalizedValue),  // 用于字号
          originalValue: v  // 保留原始销量用于 tooltip
        }
      })
      
      console.log('updateChart with', limitedData.length, 'items')
      
      const option = {
        backgroundColor: 'transparent',
        color: colorList,
        tooltip: {
          show: true,
          trigger: 'item',
          formatter: params => {
            // 优先使用 originalValue（真实销量），否则使用 value
            const realValue = params.data.originalValue !== undefined 
              ? params.data.originalValue 
              : params.value
            return `<div style="padding: 5px;">
              <div style="font-weight: bold; color: #ffdb5c; font-size: 14px;">${params.name}</div>
              <div style="color: #c3cbde; font-size: 12px; margin-top: 4px;">销量: ${realValue.toLocaleString()}</div>
            </div>`
          }
        },
        series: [{
          name: '品牌车型销量',
          type: 'wordCloud',
          shape: 'circle',
          gridSize: 4,
          sizeRange: [14, 50],
          rotationRange: [-30, 30],
          rotationStep: 30,
          width: '100%',
          height: '100%',
          left: 'center',
          top: 'center',
          drawOutOfBound: true,
          textStyle: {
            normal: {
              fontFamily: 'Microsoft YaHei, sans-serif',
              fontWeight: 'bold',
              color: function () {
                return colorList[Math.floor(Math.random() * colorList.length)]
              }
            },
            emphasis: {
              color: '#fff',
              textShadowBlur: 15,
              textShadowColor: '#3fc0fb'
            }
          },
          data: limitedData
        }]
      }
      
      this.chart.setOption(option, true)
    }
  }
}
</script>

<style scoped>
.wordcloud-chart {
  width: 100%;
  height: 100%;
  min-height: 320px;
}
</style>