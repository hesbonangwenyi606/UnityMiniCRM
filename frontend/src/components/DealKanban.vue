<template>
  <v-container>
    <v-row>
      <v-col v-for="stage in stages" :key="stage">
        <v-card>
          <v-card-title class="text-h6">{{ stage }}</v-card-title>
          <v-card-text>
            <v-list>
              <v-list-item
                v-for="deal in dealsByStage(stage)"
                :key="deal.id"
                @click="nextStage(deal)"
                class="hoverable"
              >
                {{ deal.title }} - ${{ deal.amount }}
              </v-list-item>
            </v-list>
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>
  </v-container>
</template>

<script>
import axios from '../services/api'

export default {
  name: 'DealKanban',
  data() {
    return {
      stages: ['lead', 'qualified', 'proposal', 'negotiation', 'won', 'lost'],
      deals: [],
    }
  },
  mounted() {
    this.fetchDeals()
  },
  methods: {
    async fetchDeals() {
      try {
        const res = await axios.get('/deals/')
        this.deals = res.data
      } catch (err) {
        console.error('Error fetching deals:', err)
      }
    },
    dealsByStage(stage) {
      return this.deals.filter(d => d.stage === stage)
    },
    async nextStage(deal) {
      const idx = this.stages.indexOf(deal.stage)
      const next = this.stages[(idx + 1) % this.stages.length]
      try {
        await axios.patch(`/deals/${deal.id}/`, { stage: next })
        this.fetchDeals()
      } catch (err) {
        console.error('Error updating deal stage:', err)
      }
    },
  },
}
</script>

<style scoped>
.hoverable {
  cursor: pointer;
  transition: background 0.2s;
}
.hoverable:hover {
  background-color: #f0f0f0;
}
</style>
