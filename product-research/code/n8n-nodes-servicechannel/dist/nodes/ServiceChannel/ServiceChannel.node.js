"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.ServiceChannel = void 0;
const n8n_workflow_1 = require("n8n-workflow");
const baseURL = '={{$credentials.environment === "sandbox" ? "https://sb2api.servicechannel.com" : "https://api.servicechannel.com"}}';
class ServiceChannel {
    constructor() {
        this.description = {
            displayName: 'ServiceChannel',
            name: 'serviceChannel',
            icon: 'file:servicechannel.svg',
            group: ['transform'],
            version: 1,
            subtitle: '={{$parameter["operation"] + ": " + $parameter["resource"]}}',
            description: 'Interact with the ServiceChannel API (work orders, invoices, proposals)',
            defaults: {
                name: 'ServiceChannel',
            },
            inputs: [n8n_workflow_1.NodeConnectionTypes.Main],
            outputs: [n8n_workflow_1.NodeConnectionTypes.Main],
            credentials: [
                {
                    name: 'serviceChannelApi',
                    required: true,
                },
            ],
            requestDefaults: {
                baseURL,
                headers: {
                    Accept: 'application/json',
                    'Content-Type': 'application/json',
                },
            },
            properties: [
                {
                    displayName: 'Resource',
                    name: 'resource',
                    type: 'options',
                    noDataExpression: true,
                    options: [
                        { name: 'Work Order', value: 'workOrder' },
                        { name: 'Invoice', value: 'invoice' },
                        { name: 'Proposal', value: 'proposal' },
                    ],
                    default: 'workOrder',
                },
                {
                    displayName: 'Operation',
                    name: 'operation',
                    type: 'options',
                    noDataExpression: true,
                    displayOptions: { show: { resource: ['workOrder'] } },
                    options: [
                        {
                            name: 'List (OData)',
                            value: 'list',
                            action: 'List work orders',
                            description: 'Query work orders via OData',
                            routing: {
                                request: {
                                    method: 'GET',
                                    url: '/v3/odata/workorders',
                                },
                            },
                        },
                        {
                            name: 'Get',
                            value: 'get',
                            action: 'Get a work order',
                            routing: {
                                request: {
                                    method: 'GET',
                                    url: '=/v3/workorders/{{$parameter["workOrderId"]}}',
                                },
                            },
                        },
                        {
                            name: 'Create',
                            value: 'create',
                            action: 'Create a work order',
                            routing: {
                                request: {
                                    method: 'POST',
                                    url: '/v3/workorders',
                                },
                            },
                        },
                        {
                            name: 'Update Status',
                            value: 'updateStatus',
                            action: 'Update work order status',
                            routing: {
                                request: {
                                    method: 'POST',
                                    url: '=/v3/workorders/{{$parameter["workOrderId"]}}/status',
                                },
                            },
                        },
                        {
                            name: 'Complete',
                            value: 'complete',
                            action: 'Complete a work order',
                            routing: {
                                request: {
                                    method: 'POST',
                                    url: '=/v3/workorders/{{$parameter["workOrderId"]}}/complete',
                                },
                            },
                        },
                        {
                            name: 'Cancel',
                            value: 'cancel',
                            action: 'Cancel a work order',
                            routing: {
                                request: {
                                    method: 'POST',
                                    url: '=/v3/workorders/{{$parameter["workOrderId"]}}/cancel',
                                },
                            },
                        },
                    ],
                    default: 'list',
                },
                {
                    displayName: 'Operation',
                    name: 'operation',
                    type: 'options',
                    noDataExpression: true,
                    displayOptions: { show: { resource: ['invoice'] } },
                    options: [
                        {
                            name: 'List (OData)',
                            value: 'list',
                            action: 'List invoices',
                            routing: {
                                request: {
                                    method: 'GET',
                                    url: '/v3/odata/invoices',
                                },
                            },
                        },
                        {
                            name: 'Get',
                            value: 'get',
                            action: 'Get an invoice',
                            routing: {
                                request: {
                                    method: 'GET',
                                    url: '=/v3/invoices/{{$parameter["invoiceId"]}}',
                                },
                            },
                        },
                        {
                            name: 'Create',
                            value: 'create',
                            action: 'Create an invoice on a work order',
                            routing: {
                                request: {
                                    method: 'POST',
                                    url: '=/v3/workorders/{{$parameter["workOrderId"]}}/invoices',
                                },
                            },
                        },
                    ],
                    default: 'create',
                },
                {
                    displayName: 'Operation',
                    name: 'operation',
                    type: 'options',
                    noDataExpression: true,
                    displayOptions: { show: { resource: ['proposal'] } },
                    options: [
                        {
                            name: 'List (OData)',
                            value: 'list',
                            action: 'List proposals',
                            routing: {
                                request: {
                                    method: 'GET',
                                    url: '/v3/odata/proposals',
                                },
                            },
                        },
                        {
                            name: 'Get',
                            value: 'get',
                            action: 'Get a proposal',
                            routing: {
                                request: {
                                    method: 'GET',
                                    url: '=/v3/proposals/{{$parameter["proposalId"]}}',
                                },
                            },
                        },
                        {
                            name: 'Create',
                            value: 'create',
                            action: 'Create a proposal on a work order',
                            routing: {
                                request: {
                                    method: 'POST',
                                    url: '=/v3/workorders/{{$parameter["workOrderId"]}}/proposals',
                                },
                            },
                        },
                        {
                            name: 'Approve',
                            value: 'approve',
                            action: 'Approve a proposal',
                            routing: {
                                request: {
                                    method: 'POST',
                                    url: '=/v3/proposals/{{$parameter["proposalId"]}}/approve',
                                },
                            },
                        },
                        {
                            name: 'Reject',
                            value: 'reject',
                            action: 'Reject a proposal',
                            routing: {
                                request: {
                                    method: 'POST',
                                    url: '=/v3/proposals/{{$parameter["proposalId"]}}/reject',
                                },
                            },
                        },
                    ],
                    default: 'list',
                },
                {
                    displayName: 'Work Order ID',
                    name: 'workOrderId',
                    type: 'string',
                    default: '',
                    required: true,
                    displayOptions: {
                        show: {
                            resource: ['workOrder'],
                            operation: ['get', 'updateStatus', 'complete', 'cancel'],
                        },
                    },
                    description: 'Numeric ServiceChannel work order ID',
                },
                {
                    displayName: 'Work Order ID',
                    name: 'workOrderId',
                    type: 'string',
                    default: '',
                    required: true,
                    displayOptions: {
                        show: {
                            resource: ['invoice'],
                            operation: ['create'],
                        },
                    },
                    description: 'Work order to attach the invoice to',
                },
                {
                    displayName: 'Work Order ID',
                    name: 'workOrderId',
                    type: 'string',
                    default: '',
                    required: true,
                    displayOptions: {
                        show: {
                            resource: ['proposal'],
                            operation: ['create'],
                        },
                    },
                    description: 'Work order to attach the proposal to',
                },
                {
                    displayName: 'Invoice ID',
                    name: 'invoiceId',
                    type: 'string',
                    default: '',
                    required: true,
                    displayOptions: {
                        show: { resource: ['invoice'], operation: ['get'] },
                    },
                },
                {
                    displayName: 'Proposal ID',
                    name: 'proposalId',
                    type: 'string',
                    default: '',
                    required: true,
                    displayOptions: {
                        show: {
                            resource: ['proposal'],
                            operation: ['get', 'approve', 'reject'],
                        },
                    },
                },
                {
                    displayName: 'Query Options',
                    name: 'queryOptions',
                    type: 'collection',
                    placeholder: 'Add option',
                    default: {},
                    displayOptions: { show: { operation: ['list'] } },
                    options: [
                        {
                            displayName: '$filter',
                            name: 'filter',
                            type: 'string',
                            default: '',
                            description: "OData filter, e.g. status eq 'OPEN'",
                            routing: { request: { qs: { $filter: '={{$value}}' } } },
                        },
                        {
                            displayName: '$top',
                            name: 'top',
                            type: 'number',
                            default: 50,
                            typeOptions: { minValue: 1, maxValue: 1000 },
                            routing: { request: { qs: { $top: '={{$value}}' } } },
                        },
                        {
                            displayName: '$skip',
                            name: 'skip',
                            type: 'number',
                            default: 0,
                            typeOptions: { minValue: 0 },
                            routing: { request: { qs: { $skip: '={{$value}}' } } },
                        },
                        {
                            displayName: '$orderby',
                            name: 'orderby',
                            type: 'string',
                            default: '',
                            description: 'e.g. CreatedDate desc',
                            routing: { request: { qs: { $orderby: '={{$value}}' } } },
                        },
                        {
                            displayName: '$select',
                            name: 'select',
                            type: 'string',
                            default: '',
                            description: 'Comma-separated field list',
                            routing: { request: { qs: { $select: '={{$value}}' } } },
                        },
                        {
                            displayName: '$expand',
                            name: 'expand',
                            type: 'string',
                            default: '',
                            routing: { request: { qs: { $expand: '={{$value}}' } } },
                        },
                    ],
                },
                {
                    displayName: 'Request Body (JSON)',
                    name: 'body',
                    type: 'json',
                    default: '{}',
                    displayOptions: {
                        show: {
                            operation: ['create', 'updateStatus', 'complete', 'cancel', 'approve', 'reject'],
                        },
                    },
                    description: 'Raw JSON body sent to ServiceChannel. See developer.servicechannel.com for schema.',
                    routing: {
                        request: {
                            body: '={{ JSON.parse($value) }}',
                        },
                    },
                },
            ],
        };
    }
}
exports.ServiceChannel = ServiceChannel;
//# sourceMappingURL=ServiceChannel.node.js.map