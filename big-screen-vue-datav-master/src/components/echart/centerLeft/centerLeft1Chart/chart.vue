<template>
  <div ref="chartRef">
    <Echart
      :options="options"
      id="centreLeft1Chart"
      height="200px"
      width="260px"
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
      currentIndex: 0,
      timer: null,
      chartInstance: null
    };
  },
  components: {
    Echart,
  },
  props: {
    cdata: {
      type: Array,
      default: () => []
    },
  },
  mounted() {
    this.$nextTick(() => {
      this.startAutoPlay()
    })
  },
  beforeDestroy() {
    this.stopAutoPlay()
  },
  methods: {
    startAutoPlay() {
      this.stopAutoPlay()
      if (this.cdata.length <= 1) return
      this.timer = setInterval(() => {
        this.currentIndex = (this.currentIndex + 1) % this.cdata.length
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
    }
  },
  watch: {
    cdata: {
      handler (newData) {
        const legendData = newData.map(item => item.name)
        this.options = {
          color: [
            "#37a2da",
            "#32c5e9",
            "#9fe6b8",
            "#ffdb5c",
            "#ff9f7f",
            "#fb7293",
            "#e7bcf3",
            "#8378ea"
          ],
          tooltip: {
            trigger: "item",
            formatter: "{a} <br/>{b} : {c} ({d}%)"
          },
          legend: {
            orient: "horizontal",
            icon: "circle",
            bottom: 0,
            x: "center",
            data: legendData,
            textStyle: {
              color: "#fff",
              fontSize: 10
            }
          },
          series: [
            {
              name: "品牌销量占比",
              type: "pie",
              radius: ["35%", "70%"],
              center: ["50%", "40%"],
              avoidLabelOverlap: false,
              itemStyle: {
                borderRadius: 4,
                borderColor: "#1a1a2e",
                borderWidth: 2
              },
              label: {
                show: false
              },
              emphasis: {
                label: {
                  show: true,
                  fontSize: 12,
                  fontWeight: "bold"
                },
                itemStyle: {
                  shadowBlur: 10,
                  shadowOffsetX: 0,
                  shadowColor: 'rgba(0, 0, 0, 0.5)'
                }
              },
              data: newData
            }
          ]
        }
        this.currentIndex = 0
        this.startAutoPlay()
      },
      immediate: true,
      deep: true
    }
  }
};
</script>

<style lang="scss" scoped>
</style>