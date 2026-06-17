<template>
  <div class="bar-chart-wrapper">
    <Echart
      :options="options"
      id="centreRight2BarChart"
      :height="chartHeight"
      width="100%"
    ></Echart>
  </div>
</template>

<script>
import Echart from '@/common/echart'
export default {
  data () {
    return {
      options: {},
      chartHeight: '220px',
      defaultData: {
        categories: ['0-5w', '5-10w', '10-20w', '20-30w', '30w以上'],
        barData: [50000, 120000, 180000, 80000, 30000]
      }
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
      }, 100)
    })
    window.addEventListener('resize', this.handleResize)
  },
  beforeDestroy () {
    window.removeEventListener('resize', this.handleResize)
  },
  watch: {
    cdata: {
      handler () {
        this.$nextTick(() => {
          setTimeout(() => {
            this.updateChart()
          }, 100)
        })
      },
      deep: true
    }
  },
  methods: {
    updateHeight () {
      const wrapper = this.$el.querySelector('.bar-chart-wrapper')
      if (wrapper) {
        const parentHeight = wrapper.parentElement.offsetHeight
        if (parentHeight > 0) {
          this.chartHeight = Math.round(parentHeight * 0.55) + 'px'
        }
      }
    },
    handleResize () {
      this.updateHeight()
      this.updateChart()
    },
    updateChart () {
      let data = this.cdata
      if (!data || !data.categories || !data.barData) {
        data = this.defaultData
      }
      const colors = [
        new this.$echarts.graphic.LinearGradient(0, 0, 1, 0, [
          { offset: 0, color: '#3EACE5' },
          { offset: 1, color: '#50E3C2' }
        ]),
        new this.$echarts.graphic.LinearGradient(0, 0, 1, 0, [
          { offset: 0, color: '#956FD4' },
          { offset: 1, color: '#3EACE5' }
        ]),
        new this.$echarts.graphic.LinearGradient(0, 0, 1, 0, [
          { offset: 0, color: '#A0E7A0' },
          { offset: 1, color: '#50E3C2' }
        ]),
        new this.$echarts.graphic.LinearGradient(0, 0, 1, 0, [
          { offset: 0, color: '#F5A623' },
          { offset: 1, color: '#F02FC2' }
        ]),
        new this.$echarts.graphic.LinearGradient(0, 0, 1, 0, [
          { offset: 0, color: '#F02FC2' },
          { offset: 1, color: '#956FD4' }
        ])
      ]
      this.options = {
        tooltip: {
          trigger: 'axis',
          axisPointer: { type: 'shadow' },
          backgroundColor: 'rgba(15,25,50,0.85)',
          borderColor: 'rgba(58,143,253,0.5)',
          borderWidth: 1,
          textStyle: { color: '#fff', fontSize: 12 },
          formatter: function (params) {
            const item = params[0]
            return `<div style="padding:4px 8px;">
              <div style="font-weight:bold;color:#ffdb5c;margin-bottom:4px;">${item.name}</div>
              <span style="display:inline-block;width:8px;height:8px;border-radius:50%;background:${item.color};margin-right:6px;"></span>
              销量: <span style="color:#fff;font-weight:bold;margin-left:4px;">${item.value.toLocaleString()} 台</span>
            </div>`
          }
        },
        grid: {
          left: '12%',
          right: '5%',
          top: 5,
          bottom: 25,
          containLabel: true
        },
        xAxis: {
          type: 'value',
          show: true,
          axisLine: { show: false },
          axisTick: { show: false },
          splitLine: {
            show: true,
            lineStyle: { color: 'rgba(180,180,180,0.08)', type: 'dashed' }
          },
          axisLabel: {
            color: '#B4B4B4',
            fontSize: 9,
            formatter: function (v) {
              if (v >= 10000) return (v / 10000).toFixed(0) + 'w'
              return v
            }
          }
        },
        yAxis: {
          type: 'category',
          data: data.categories,
          axisLine: { show: false },
          axisTick: { show: false },
          axisLabel: {
            color: '#fff',
            fontSize: 12
          }
        },
        series: [
          {
            name: '销量',
            type: 'bar',
            barWidth: 18,
            showBackground: true,
            backgroundStyle: {
              color: 'rgba(58,143,253,0.08)',
              borderRadius: 9
            },
            itemStyle: {
              normal: {
                barBorderRadius: 9,
                color: function (params) {
                  return colors[params.dataIndex % colors.length]
                }
              }
            },
            data: data.barData
          }
        ]
      }
    }
  }
};
</script>

<style scoped>
.bar-chart-wrapper {
  width: 100%;
  flex: 1;
  min-height: 0;
}
</style>
