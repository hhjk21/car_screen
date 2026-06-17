<template>
  <div class="pie-chart-wrapper">
    <Echart
      :options="options"
      id="centerRight2Chart"
      :height="chartHeight"
      width="100%"
      ref="echartRef"
    ></Echart>
  </div>
</template>

<script>
import Echart from '@/common/echart'
export default {
  data () {
    return {
      options: {},
      chartHeight: '180px',
      currentIndex: 0,
      timer: null
    };
  },
  components: {
    Echart,
  },
  props: {
    cdata: {
      type: Object,
      default: () => ({})
    },
  },
  mounted () {
    this.$nextTick(() => {
      setTimeout(() => {
        this.updateChart()
        this.updateHeight()
        this.startAutoPlay()
      }, 100)
    })
    window.addEventListener('resize', this.handleResize)
  },
  beforeDestroy () {
    window.removeEventListener('resize', this.handleResize)
    this.stopAutoPlay()
  },
  methods: {
    startAutoPlay() {
      this.stopAutoPlay()
      const data = this.cdata
      if (!data || !data.pieData || data.pieData.length <= 1) return
      this.timer = setInterval(() => {
        this.currentIndex = (this.currentIndex + 1) % data.pieData.length
        this.highlightItem(this.currentIndex)
      }, 2000)
    },
    stopAutoPlay() {
      if (this.timer) {
        clearInterval(this.timer)
        this.timer = null
      }
    },
    highlightItem(index) {
      const chart = this.$refs.echartRef
      if (chart && chart.chart) {
        chart.chart.dispatchAction({
          type: 'downplay',
          seriesIndex: 0
        })
        chart.chart.dispatchAction({
          type: 'highlight',
          seriesIndex: 0,
          dataIndex: index
        })
        chart.chart.dispatchAction({
          type: 'showTip',
          seriesIndex: 0,
          dataIndex: index
        })
      }
    },
    updateHeight () {
      const wrapper = this.$el.querySelector('.pie-chart-wrapper')
      if (wrapper) {
        const parentHeight = wrapper.parentElement.offsetHeight
        if (parentHeight > 0) {
          this.chartHeight = Math.round(parentHeight * 0.45) + 'px'
        }
      }
    },
    handleResize () {
      this.updateHeight()
      this.updateChart()
    },
    updateChart () {
      const data = this.cdata
      if (!data || !data.pieData || data.pieData.length === 0) {
        return
      }
      const pieData = data.pieData
      const total = data.total || 0
      const firstVal = pieData[0].value
      const firstPercent = total > 0 ? Math.round(firstVal / total * 100) : 0
      const firstName = pieData[0].name

      const colors = ['#3EACE5', '#50E3C2', '#956FD4', '#F5A623', '#F02FC2']
      this.options = {
        color: colors,
        tooltip: {
          trigger: 'item',
          backgroundColor: 'rgba(15,25,50,0.85)',
          borderColor: 'rgba(58,143,253,0.5)',
          borderWidth: 1,
          textStyle: { color: '#fff', fontSize: 12 },
          formatter: function (p) {
            return `<div style="padding:4px 8px;">
              <span style="display:inline-block;width:8px;height:8px;border-radius:50%;background:${p.color};margin-right:6px;"></span>
              ${p.name}<br/>
              <span style="margin-left:14px;color:#fff;font-weight:bold;">${p.value.toLocaleString()} 台 (${p.percent}%)</span>
            </div>`
          }
        },
        series: [
          {
            name: '价格区间占比',
            type: 'pie',
            radius: ['35%', '65%'],
            center: ['50%', '50%'],
            avoidLabelOverlap: false,
            startAngle: 90,
            label: {
              show: false,
              position: 'center',
              formatter: function () {
                return firstPercent + '%\n' + firstName
              },
              fontSize: 16,
              fontWeight: 'bold',
              color: '#fff'
            },
            emphasis: {
              scale: true,
              scaleSize: 5,
              label: {
                show: false,
                fontSize: 18,
                fontWeight: 'bold',
                color: '#fff',
                formatter: function (params) {
                  return params.percent + '%\n' + params.name
                }
              },
              itemStyle: {
                shadowBlur: 10,
                shadowOffsetX: 0,
                shadowColor: 'rgba(0, 0, 0, 0.5)'
              }
            },
            labelLine: { show: false },
            data: pieData
          }
        ]
      }
      this.currentIndex = 0
      this.startAutoPlay()
    }
  }
};
</script>

<style scoped>
.pie-chart-wrapper {
  width: 100%;
  flex: 1;
  min-height: 0;
}
</style>
