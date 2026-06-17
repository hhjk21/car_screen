<template>
  <div>
    <!-- 品牌销量统计 -->
    <Echart
      :options="options"
      id="bottomLeftChart"
      height="480px"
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
  watch: {
    cdata: {
      handler (newData) {
        if (!newData || !newData.category) return
        this.options = {
          tooltip: {
            trigger: "axis",
            backgroundColor: "rgba(15,25,50,0.85)",
            borderColor: "rgba(58,143,253,0.5)",
            borderWidth: 1,
            textStyle: {
              color: "#fff",
              fontSize: 12
            },
            axisPointer: {
              type: "shadow",
              label: {
                show: true,
                backgroundColor: "#7B7DDC"
              }
            },
            formatter: function(params) {
              let result = `<div style="padding:4px 8px;font-weight:bold;color:#ffdb5c;">${params[0].name}</div>`
              params.forEach(item => {
                let value = item.seriesName === '增长率'
                  ? (item.value * 100).toFixed(1) + '%'
                  : item.value.toLocaleString()
                result += `<div style="margin-top:4px;">
                  <span style="display:inline-block;width:8px;height:8px;border-radius:50%;background:${item.color};margin-right:6px;"></span>
                  ${item.seriesName}: <span style="color:#fff;font-weight:bold;margin-left:6px;">${value}</span>
                </div>`
              })
              return result
            }
          },
          legend: {
            data: ["销量", "车型数", "增长率"],
            textStyle: {
              color: "#B4B4B4"
            },
            top: "0%",
            icon: "circle"
          },
          grid: {
            x: "8%",
            width: "88%",
            y: "8%",
            height: "75%"
          },
          xAxis: {
            type: "category",
            data: newData.category,
            axisLine: {
              lineStyle: {
                color: "#B4B4B4"
              }
            },
            axisTick: {
              show: false
            },
            axisLabel: {
              color: "#fff",
              fontSize: 10,
              interval: 0,
              rotate: 30
            }
          },
          yAxis: [
            {
              type: "value",
              name: "销量(辆)",
              nameTextStyle: {
                color: "#B4B4B4",
                fontSize: 10
              },
              splitLine: { 
                show: true,
                lineStyle: {
                  color: "rgba(180,180,180,0.1)",
                  type: "dashed"
                }
              },
              axisLine: {
                lineStyle: {
                  color: "#B4B4B4"
                }
              },
              axisLabel: {
                color: "#B4B4B4",
                formatter: function(value) {
                  if (value >= 10000) {
                    return (value / 10000).toFixed(1) + '万'
                  }
                  return value
                }
              }
            },
            {
              type: "value",
              name: "增长率(%)",
              nameTextStyle: {
                color: "#B4B4B4",
                fontSize: 10
              },
              splitLine: { show: false },
              axisLine: {
                lineStyle: {
                  color: "#B4B4B4"
                }
              },
              axisLabel: {
                color: "#B4B4B4",
                formatter: "{value}%"
              }
            }
          ],
          series: [
            {
              name: "增长率",
              type: "line",
              smooth: true,
              showAllSymbol: true,
              symbol: "emptyCircle",
              symbolSize: 8,
              yAxisIndex: 1,
              itemStyle: {
                normal: {
                  color: "#F02FC2"
                }
              },
              lineStyle: {
                width: 2
              },
              data: newData.rateData
            },
            {
              name: "销量",
              type: "bar",
              barWidth: 14,
              itemStyle: {
                normal: {
                  barBorderRadius: 5,
                  color: new this.$echarts.graphic.LinearGradient(0, 0, 0, 1, [
                    { offset: 0, color: "#956FD4" },
                    { offset: 1, color: "#3EACE5" }
                  ])
                }
              },
              data: newData.barData
            },
            {
              name: "车型数",
              type: "bar",
              barGap: "-100%",
              barWidth: 14,
              itemStyle: {
                normal: {
                  barBorderRadius: 5,
                  color: new this.$echarts.graphic.LinearGradient(0, 0, 0, 1, [
                    { offset: 0, color: "rgba(156,107,211,0.8)" },
                    { offset: 0.2, color: "rgba(156,107,211,0.5)" },
                    { offset: 1, color: "rgba(156,107,211,0.2)" }
                  ])
                }
              },
              z: -12,
              data: newData.lineData
            }
          ]
        }
      },
      immediate: true,
      deep: true
    },
  },
}
</script>