local dap = require("dap")
local python = vim.fn.getcwd() .. "/.venv/bin/python"

dap.adapters.python = {
    type = 'executable',
    command = python,
    args = { '-m', 'debugpy.adapter' }
}

dap.configurations.python = {
    {
        type = 'python',
        request = 'launch',
        name = "Launch file",
        program = "${file}",
        pythonPath = function()
            return python
        end,
    }
}

