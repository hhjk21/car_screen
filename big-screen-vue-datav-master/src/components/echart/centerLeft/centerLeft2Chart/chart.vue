<template>
  <div ref="chartRef" style="width: 100%; height: 360px;"></div>
</template>

<script>
import echarts from 'echarts'
import 'echarts-wordcloud'

export default {
  data() {
    return {
      chart: null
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
        this.updateChart(newData)
      },
      immediate: true,
      deep: true
    }
  },
  mounted() {
    this.initChart()
  },
  beforeDestroy() {
    if (this.chart) {
      this.chart.dispose()
      this.chart = null
    }
  },
  methods: {
    initChart() {
      try {
        this.chart = echarts.init(this.$refs.chartRef)
        this.updateChart(this.cdata)
      } catch (error) {
        console.error('ECharts init error:', error)
      }
    },
    updateChart(data) {
      if (!this.chart) return
      
      // 16色调色板
      const colorList = [
        '#37a2da', '#32c5e9', '#9fe6b8', '#ffdb5c', '#ff9f7f',
        '#fb7293', '#e7bcf3', '#8378ea', '#46c9aa', '#ff6b6b',
        '#feca57', '#5f27cd', '#00d2d3', '#ff9ff3', '#54a0ff', '#5f9ee3'
      ]
      
      // 限制数据量在30个以内，让显示更完整
      const limitedData = data.slice(0, 30)
      
      const option = {
        // ECharts 4 的调色板
        color: colorList,
        tooltip: {
          show: true,
          trigger: 'item',
          formatter: params => {
            return `<div style="padding: 5px;">
              <div style="font-weight: bold; color: #ffdb5c; font-size: 14px;">${params.name}</div>
              <div style="color: #c3cbde; font-size: 12px; margin-top: 4px;">销量: ${params.value}</div>
            </div>`
          },
          textStyle: {
            fontSize: 14
          }
        },
        series: [{
          name: '品牌车型销量',
          type: 'wordCloud',
          shape: 'circle',
          gridSize: 2,
          sizeRange: [10, 28],
          rotationRange: [-30, 30],
          rotationStep: 30,
          width: '100%',
          height: '100%',
          left: 'center',
          top: 'center',
          drawOutOfBound: false,
          // ECharts 4 wordCloud 的 textStyle.color 是函数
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