<template>
  <div>
    <Chart :cdata="cdata" />
  </div>
</template>

<script>
import Chart from './chart.vue';
export default {
  data () {
    return {
      cdata: []
    }
  },
  components: {
    Chart,
  },
  mounted () {
    this.fetchData()
  },
  methods: {
    async fetchData() {
      try {
        const res = await this.$http.get('myApp/centerLeft2/')
        if (res.data.wordCloudData) {
          this.cdata = res.data.wordCloudData
        }
      } catch (error) {
        console.error('获取词云数据失败：', error)
        this.cdata = [
          { name: '比亚迪 秦', value: 236129 },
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
          { name: '小米 SU7', value: 32450 }
        ]
      }
    }
  }
}
</script>

<style lang="scss" scoped>
</style>