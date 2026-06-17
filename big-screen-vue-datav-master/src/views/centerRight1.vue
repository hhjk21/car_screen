<template>
  <div id="centerRight1">
    <div class="bg-color-black">
      <div class="title-bar">
        <icon name="list" class="title-icon"></icon>
        <span class="title-text">任务完成排行榜</span>
        <span class="title-tag">油车电车</span>
      </div>
      <div class="body-box">
        <dv-scroll-board class="dv-scr-board" :config="config" />
      </div>
    </div>
  </div>
</template>

<script>
export default {
  data() {
    return {
      config: {
          header: ['#', '车名', '销量/台', '能源'],
          data: [
            ['1', '星愿', '44274', '<span class="energy-electric">纯电动</span>'],
            ['2', 'Model Y', '30766', '<span class="energy-electric">纯电动</span>'],
            ['3', '五菱宏光MINIEV', '27337', '<span class="energy-electric">纯电动</span>'],
            ['4', '轩逸', '26337', '<span class="energy-gas">汽油</span>'],
            ['5', '小米SU7', '24410', '<span class="energy-electric">纯电动</span>'],
            ['6', '比亚迪宋', '22951', '<span class="energy-electric">纯电动</span>'],
            ['7', '海豚', '20375', '<span class="energy-electric">纯电动</span>'],
            ['8', '秦PLUS', '19839', '<span class="energy-hybrid">插电式混合动力</span>'],
            ['9', '卡罗拉', '19737', '<span class="energy-gas">汽油</span>'],
            ['10', '朗逸', '19161', '<span class="energy-gas">汽油</span>']
          ],
          rowNum: 7,
          headerHeight: 35,
          headerBGC: '#0f1325',
          oddRowBGC: '#0f1325',
          evenRowBGC: '#171c33',
          index: false,
          columnWidth: [50],
          align: ['center']
        }
    }
  },
  mounted() {
    this.fetchData()
  },
  methods: {
    fetchData() {
      this.$http.get('myApp/centerRight1/').then(res => {
        if (res && res.data) {
          const data = res.data
          this.config.header = data.header
          this.config.data = data.data.map(item => {
            const energy = item[3]
            let energyClass = 'energy-gas'
            if (energy === '纯电动') {
              energyClass = 'energy-electric'
            } else if (energy === '插电式混合动力' || energy === '增程式') {
              energyClass = 'energy-hybrid'
            }
            return [
              item[0],
              item[1],
              item[2],
              `<span class="${energyClass}">${energy}</span>`
            ]
          })
        }
      }).catch(err => {
        console.warn('centerRight1 接口异常，使用原有数据', err)
      })
    }
  }
}
</script>

<style lang="scss" scoped>
$box-height: 410px;
$box-width: 300px;
#centerRight1 {
  padding: 16px;
  padding-top: 20px;
  height: $box-height;
  width: $box-width;
  border-radius: 5px;
  .bg-color-black {
    height: $box-height - 30px;
    border-radius: 10px;
  }
  .title-bar {
    display: flex;
    align-items: center;
    padding: 8px 12px;
  }
  .title-icon {
    color: #3EACE5;
    margin-right: 8px;
  }
  .title-text {
    color: #c3cbde;
    font-size: 14px;
    font-weight: bold;
  }
  .title-tag {
    color: #FF6B6B;
    font-size: 12px;
    font-weight: bold;
    margin-left: 8px;
    padding: 2px 6px;
    background: rgba(255, 107, 107, 0.15);
    border-radius: 4px;
  }
  .body-box {
    border-radius: 10px;
    overflow: hidden;
    .dv-scr-board {
      width: 270px;
      height: 340px;
    }
  }
  :deep(.energy-electric) {
    color: #50E3C2;
  }
  :deep(.energy-gas) {
    color: #F5A623;
  }
  :deep(.energy-hybrid) {
    color: #956FD4;
  }
}
</style>
