<template>
  <div id="center">
    <div class="up">
      <div class="bg-color-black item">
        <p class="ml-3 colorBlue fw-b fs-xl">车辆总数据</p>
        <div class="ml-1 mt-2 pl-3">
          <span class="text-white">{{ (centerData?.sumCar || 0) }}辆</span>
        </div>
      </div>
      <div class="bg-color-black item">
        <p class="ml-3 colorBlue fw-b fs-xl">销量最多汽车</p>
        <div class="ml-1 mt-2 pl-3">
          <span class="text-white">{{ centerData?.topCar || '-' }}</span>
        </div>
      </div>
      <div class="bg-color-black item">
        <p class="ml-3 colorBlue fw-b fs-xl">车辆最高销售额</p>
        <div class="ml-1 mt-2 pl-3">
          <span class="text-white">{{ (centerData?.highVolume || 0) }}辆</span>
        </div>
      </div>
      <div class="bg-color-black item">
        <p class="ml-3 colorBlue fw-b fs-xl">销售最多车型</p>
        <div class="ml-1 mt-2 pl-3">
          <span class="text-white">{{ centerData?.mostModel || '-' }}</span>
        </div>
      </div>
      <div class="bg-color-black item">
        <p class="ml-3 colorBlue fw-b fs-xl">车型最多品牌</p>
        <div class="ml-1 mt-2 pl-3">
          <span class="text-white">{{ centerData?.mostBrand || '-' }}</span>
        </div>
      </div>
      <div class="bg-color-black item">
        <p class="ml-3 colorBlue fw-b fs-xl">车辆平均价格</p>
        <div class="ml-1 mt-2 pl-3">
          <span class="text-white">{{ (centerData?.averagePrice || 0).toFixed(2) }}万</span>
        </div>
      </div>
    </div>
    <div class="down">
      <div class="ranking bg-color-black">
        <span>
          <icon name="chart-pie" class="text-icon"></icon>
        </span>
        <span class="title">汽车品牌榜</span>
        <dv-scroll-ranking-board class="dv-scr-rank-board mt-1" :config="rankingConfig" />
      </div>
      <div class="percent">
        <div class="item bg-color-black">
          <span>油车占有率</span>
          <CenterChart
            :id="rate[0].id"
            :tips="centerData?.fuelCarRate || 0"
            :colorObj="rate[0].colorData"
          />
        </div>
        <div class="item bg-color-black">
          <span>电车占有率</span>
          <CenterChart
            :id="rate[1].id"
            :tips="centerData?.electricCarRate || 0"
            :colorObj="rate[1].colorData"
          />
        </div>
        <div class="water">
          <span class="water-title">油电混合比率</span>
          <dv-water-level-pond class="dv-wa-le-po" :config="waterConfig" />
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import CenterChart from '@/components/echart/center/centerChartRate'

export default {
  data() {
    return {
      centerData: null,
      rate: [
        {
          id: 'centerRate1',
          tips: 60,
          colorData: {
            textStyle: '#3fc0fb',
            series: {
              color: ['#00bcd44a', 'transparent'],
              dataColor: {
                normal: '#03a9f4',
                shadowColor: '#97e2f5'
              }
            }
          }
        },
        {
          id: 'centerRate2',
          tips: 40,
          colorData: {
            textStyle: '#67e0e3',
            series: {
              color: ['#faf3a378', 'transparent'],
              dataColor: {
                normal: '#ff9800',
                shadowColor: '#fcebad'
              }
            }
          }
        }
      ]
    }
  },
  computed: {
    rankingConfig() {
      return {
        data: this.centerData?.brandRanking?.map(item => ({
          name: item[0],
          value: item[1]
        })) || [],
        carousel: 'single',
        unit: '款'
      }
    },
    waterConfig() {
      return {
        data: [this.centerData?.hybridRate || 0],
        shape: 'roundRect',
        formatter: '{value}%',
        waveNum: 3
      }
    }
  },
  components: {
    CenterChart
  },
  async mounted() {
    try {
      const res = await this.$http.get('myApp/center')
      this.centerData = res.data
      console.log('后端返回数据：', res.data)
    } catch (error) {
      console.error('获取数据失败：', error)
    }
  }
}
</script>

<style lang="scss" scoped>
#center {
  display: flex;
  flex-direction: column;
  .up {
    width: 100%;
    display: flex;
    flex-wrap: wrap;
    justify-content: space-around;
    .item {
          border-radius: 6px;
          padding: 8px;
          margin-top: 8px;
          width: 32%;
          height: 85px;
          .text-white {
            color: #fff;
            font-size: 24px;
            font-weight: bold;
          }
          .colorBlue {
            color: #3fc0fb;
            font-size: 14px;
            font-weight: bold;
          }
        }
  }
  .down {
    padding: 6px 4px;
    padding-bottom: 0;
    width: 100%;
    display: flex;
    height: 255px;
    justify-content: space-between;
    .bg-color-black {
      border-radius: 5px;
    }
    .ranking {
      padding: 10px;
      width: 59%;
      .title {
        color: #3fc0fb;
        font-size: 16px;
        font-weight: bold;
        display: inline-block;
        margin-bottom: 8px;
      }
      .dv-scr-rank-board {
        height: 225px;
      }
    }
    .percent {
      width: 40%;
      display: flex;
      flex-wrap: wrap;
      .item {
        width: 50%;
        height: 120px;
        span {
          margin-top: 8px;
          font-size: 14px;
          display: flex;
          justify-content: center;
        }
      }
      .water {
        width: 100%;
        .dv-wa-le-po {
          height: 120px;
        }
      }
    }
  }
}
</style>
