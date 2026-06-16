<template>
  <div id="centerLeft1">
    <div class="bg-color-black">
      <div class="d-flex pt-2 pl-2">
        <span>
          <icon name="chart-bar" class="text-icon"></icon>
        </span>
        <div class="d-flex">
          <span class="fs-xl text mx-2">品牌销量占比</span>
          <dv-decoration-3 class="dv-dec-3" />
        </div>
      </div>
      <div class="d-flex jc-center">
        <CenterLeft1Chart />
      </div>
      <div class="bottom-data">
        <div
          class="item-box mt-2"
          v-for="(item, index) in numberData"
          :key="index"
        >
          <dv-digital-flop class="dv-digital-flop" :config="item.number" />
          <p class="text">
            {{ item.text }}
          </p>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import CenterLeft1Chart from '@/components/echart/centerLeft/centerLeft1Chart'
export default {
  data() {
    return {
      numberData: [
        {
          key: 'todayBuild',
          number: {
            number: [0],
            toFixed: 0,
            textAlign: 'center',
            content: '{nt}',
            style: {
              fontSize: 20,
              color: '#ffdb5c'
            }
          },
          text: '今日新增车型'
        },
        {
          key: 'totalCompleted',
          number: {
            number: [0],
            toFixed: 0,
            textAlign: 'center',
            content: '{nt}',
            style: {
              fontSize: 20,
              color: '#ffdb5c'
            }
          },
          text: '车辆总数'
        },
        {
          key: 'compiling',
          number: {
            number: [0],
            toFixed: 0,
            textAlign: 'center',
            content: '{nt}',
            style: {
              fontSize: 20,
              color: '#ffdb5c'
            }
          },
          text: '待上市车型'
        },
        {
          key: 'failed',
          number: {
            number: [0],
            toFixed: 0,
            textAlign: 'center',
            content: '{nt}',
            style: {
              fontSize: 20,
              color: '#ffdb5c'
            }
          },
          text: '销量欠佳车型'
        }
      ]
    }
  },
  components: {
    CenterLeft1Chart
  },
  mounted() {
    this.fetchData()
  },
  methods: {
    async fetchData() {
      try {
        const res = await this.$http.get('myApp/centerLeft1')
        if (res.data) {
          this.updateNumberData(res.data)
        }
      } catch (error) {
        console.error('获取数据失败：', error)
      }
    },
    updateNumberData(data) {
      this.numberData.forEach(item => {
        const key = item.key
        if (data[key] !== undefined && data[key] !== null) {
          item.number.number[0] = data[key]
          item.number = { ...item.number }
        }
      })
    }
  }
}
</script>

<style lang="scss" scoped>
$box-width: 300px;
$box-height: 410px;

#centerLeft1 {
  padding: 16px;
  height: $box-height;
  width: $box-width;
  border-radius: 10px;
  .bg-color-black {
    height: $box-height - 30px;
    border-radius: 10px;
  }
  .text {
    color: #c3cbde;
    font-size: 12px;
    margin-top: 2px;
  }
  .dv-dec-3 {
    position: relative;
    width: 100px;
    height: 20px;
    top: -3px;
  }

  .bottom-data {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-around;
    padding: 0 5px;
    .item-box {
      width: 48%;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      .dv-digital-flop {
        width: 110px;
        height: 28px;
      }
    }
  }
}
</style>
